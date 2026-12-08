import sqlite3
import hashlib
import secrets
from pathlib import Path


# Emplacement de la base de données des utilisateurs
DOSSIER_PROJET = Path(__file__).resolve().parent.parent
CHEMIN_BASE = DOSSIER_PROJET / "utilisateurs.db"


def initialiser_base():
    """Crée la table des utilisateurs si elle n'existe pas."""

    connexion = sqlite3.connect(CHEMIN_BASE)

    connexion.execute("""
        CREATE TABLE IF NOT EXISTS utilisateurs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL COLLATE NOCASE UNIQUE,
            mot_de_passe TEXT NOT NULL,
            sel TEXT NOT NULL
        )
    """)

    connexion.commit()
    connexion.close()


def hacher_mot_de_passe(mot_de_passe, sel):
    """Hache le mot de passe avant son enregistrement."""

    resultat = hashlib.pbkdf2_hmac(
        "sha256",
        mot_de_passe.encode("utf-8"),
        bytes.fromhex(sel),
        600000
    )

    return resultat.hex()


def creer_compte(email, mot_de_passe):
    """Crée un compte si l'adresse e-mail n'existe pas déjà."""

    initialiser_base()

    email = email.strip().lower()

    if not email or "@" not in email:
        return False, "Adresse e-mail invalide."

    if len(mot_de_passe) < 8:
        return False, "Le mot de passe doit contenir au moins 8 caractères."

    sel = secrets.token_hex(16)
    mot_de_passe_hache = hacher_mot_de_passe(mot_de_passe, sel)

    try:
        connexion = sqlite3.connect(CHEMIN_BASE)

        connexion.execute(
            """
            INSERT INTO utilisateurs (email, mot_de_passe, sel)
            VALUES (?, ?, ?)
            """,
            (email, mot_de_passe_hache, sel)
        )

        connexion.commit()
        connexion.close()

        return True, "Compte créé avec succès."

    except sqlite3.IntegrityError:
        return False, "Cette adresse e-mail possède déjà un compte."


def verifier_connexion(email, mot_de_passe):
    """Vérifie les identifiants de connexion."""

    initialiser_base()

    email = email.strip().lower()

    connexion = sqlite3.connect(CHEMIN_BASE)

    utilisateur = connexion.execute(
        """
        SELECT mot_de_passe, sel
        FROM utilisateurs
        WHERE email = ?
        """,
        (email,)
    ).fetchone()

    connexion.close()

    if utilisateur is None:
        return False

    mot_de_passe_enregistre, sel = utilisateur

    mot_de_passe_hache = hacher_mot_de_passe(
        mot_de_passe,
        sel
    )

    return secrets.compare_digest(
        mot_de_passe_hache,
        mot_de_passe_enregistre
    )
