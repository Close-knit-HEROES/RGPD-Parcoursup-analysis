"""Procédures de tri RGPD de la base du projet (S51).

Groupe : …
Membres : …

Lancement (le secret est lu dans l'environnement, jamais écrit ici) :
    Windows PowerShell :  $env:SEL_PSEUDO="votre-secret" ; python scripts/tri_rgpd.py --base donnees/projet.db --date 2026-12-14
    macOS / Linux :       SEL_PSEUDO="votre-secret" python scripts/tri_rgpd.py --base donnees/projet.db --date 2026-12-14

Ce qui est déjà écrit : les paramètres, la vérification du secret, les fonctions utilitaires
(lire, ecrire_table, colonne_existe, tracer) et l'ordre d'exécution.
Ce que vous écrivez : le corps des fonctions p1_ à p6_, dans l'ordre.

Règle d'or : le script doit être rejouable. Au second passage, P1 à P5 affichent 0 ligne modifiée.
"""
import argparse
import hashlib
import hmac
import os
import re
import sqlite3
import unicodedata
from datetime import date, datetime

import pandas as pd

# =====================================================================
# Règles de la PME (page 2 du brief) : à modifier ici seulement
# =====================================================================
DUREE_CLIENTS_ANS = 3   # à compter du dernier contact émanant de la personne
DUREE_JOURNAL_ANS = 1   # journaux de connexion
AGE_CONSENTEMENT = 15   # en dessous, le consentement seul n'est pas valable

# Vos motifs et listes de mots (mercredi) : testez-les sur regex101 avant

RE_EMAIL = re.compile(r"[a-zA-Z0-9._]+@[a-zA-Z0-9-]+\.[a-zA-Z]+")

RE_TEL = re.compile(r"(0|\+33[ ]?)[1-9]([ .-]?[0-9]{2}){4}")  # Tous les formats présents dans le fichier

RE_IBAN = re.compile(r"FR[0-9]{2}([ ]?[0-9A-Z]{4}){5}[ ]?[0-9A-Z]{3}")

# Construits en lisant les commentaires
MOTS_SENSIBLES = [
    "enceinte",
    "arrêt maladie",
    "malvoyante",
    "chimiothérapie",
    "diabétique",
    "shabbat",
    "pratiquant",
    "ramadan",
    "délégué syndical",
    "militant écologiste"
]

MOTS_EXCESSIFS = [
    "désagréable",
    "à éviter",
    "mauvais payeur",
    "se méfier",
    "pénible",
    "revendicatif",
    "radin",
    "ne vaut pas la peine"
]


# =====================================================================
# Fonctions utilitaires : déjà écrites, ne pas modifier
# =====================================================================
def lire(con, requete, parametres=()):
    """Exécute une requête SELECT et renvoie un DataFrame (marche avec sqlite3 et duckdb)."""
    cur = con.execute(requete, parametres)
    colonnes = [d[0] for d in cur.description]
    return pd.DataFrame(cur.fetchall(), columns=colonnes)


def ecrire_table(con, df, nom_table):
    """Remplace complètement la table nom_table par le contenu de df."""
    if isinstance(con, sqlite3.Connection):
        df.to_sql(nom_table, con, if_exists="replace", index=False)
    else:  # duckdb
        con.register("df_temp", df)
        con.execute(f"CREATE OR REPLACE TABLE {nom_table} AS SELECT * FROM df_temp")
        con.unregister("df_temp")


def colonne_existe(con, table, colonne):
    """Vrai si la colonne existe encore (utile pour rendre P2 rejouable)."""
    return colonne in lire(con, f"SELECT * FROM {table} LIMIT 0").columns


def tracer(con, procedure, nb_lignes):
    """Affiche le résultat et l'enregistre dans la table journal_tri (preuve pour le DPO)."""
    con.execute("CREATE TABLE IF NOT EXISTS journal_tri (horodatage TEXT, procedure TEXT, lignes_modifiees INTEGER)")
    con.execute("INSERT INTO journal_tri VALUES (?, ?, ?)",
                (datetime.now().isoformat(timespec="seconds"), procedure, int(nb_lignes)))
    print(f"  {procedure:<50} {nb_lignes:>5} ligne(s)")


def date_limite(ref, annees):
    """Date de référence moins n années, au format AAAA-MM-JJ (le 29/02 devient le 28/02)."""
    try:
        return date(ref.year - annees, ref.month, ref.day).isoformat()
    except ValueError:
        return date(ref.year - annees, ref.month, 28).isoformat()


# =====================================================================
# Vos procédures : remplacez chaque TODO, puis exécutez et commitez
# =====================================================================
def p1_doublons(con):
    """P1 · Supprimer les doublons de personnes physiques dans la table clients.

    Critères :
    1. Adresse e-mail normalisée (minuscules, sans espaces superflus).
    2. Triplet (nom, prenom, date_naissance) normalisé (si la colonne
       date_naissance est encore présente, pour garantir la rejouabilité).

    Fiche conservée : la plus récente et la plus riche (date_dernier_contact
    décroissante, nb_achats décroissant, montant_total_eur décroissant,
    puis id_client croissant).
    """
    df = lire(con, "SELECT * FROM clients")
    if df.empty:
        tracer(con, "P1 doublons supprimés", 0)
        return

    def _normaliser_texte(val):
        if pd.isna(val):
            return ""
        texte = str(val).strip().lower()
        texte = unicodedata.normalize("NFKD", texte)
        return "".join(c for c in texte if not unicodedata.combining(c))

    df = df.copy()
    df["_sort_date"] = df["date_dernier_contact"].fillna("").astype(str).str.strip()
    df["_sort_achats"] = pd.to_numeric(df["nb_achats"], errors="coerce").fillna(-1)
    df["_sort_montant"] = pd.to_numeric(df["montant_total_eur"], errors="coerce").fillna(-1.0)
    df = df.sort_values(
        by=["_sort_date", "_sort_achats", "_sort_montant", "id_client"],
        ascending=[False, False, False, True],
        kind="mergesort",
    )

    ids_a_supprimer = []

    # Critère 1 : même adresse e-mail normalisée (non vide)
    df["_email_norm"] = df["email"].fillna("").astype(str).str.strip().str.lower()
    masque_email_valide = df["_email_norm"] != ""
    doublons_email = masque_email_valide & df.loc[masque_email_valide].duplicated(
        subset=["_email_norm"], keep="first"
    ).reindex(df.index, fill_value=False)

    if doublons_email.any():
        ids_a_supprimer.extend(df.loc[doublons_email, "id_client"].tolist())
        df = df.loc[~doublons_email].copy()

    # Critère 2 : même triplet (nom, prenom, date_naissance) normalisé
    # Vérifier la présence de date_naissance car P2 la supprime au premier passage.
    if colonne_existe(con, "clients", "date_naissance") and not df.empty:
        df["_nom_norm"] = df["nom"].map(_normaliser_texte)
        df["_prenom_norm"] = df["prenom"].map(_normaliser_texte)
        df["_ddn_norm"] = df["date_naissance"].fillna("").astype(str).str.strip()
        masque_triplet_valide = (
            (df["_nom_norm"] != "")
            & (df["_prenom_norm"] != "")
            & (df["_ddn_norm"] != "")
        )
        doublons_triplet = masque_triplet_valide & df.loc[masque_triplet_valide].duplicated(
            subset=["_nom_norm", "_prenom_norm", "_ddn_norm"], keep="first"
        ).reindex(df.index, fill_value=False)

        if doublons_triplet.any():
            ids_a_supprimer.extend(df.loc[doublons_triplet, "id_client"].tolist())

    ph = "?" if isinstance(con, sqlite3.Connection) else "%s"
    for id_client in ids_a_supprimer:
        con.execute(f"DELETE FROM clients WHERE id_client = {ph}", (id_client,))

    tracer(con, "P1 doublons supprimés", len(ids_a_supprimer))


def p2_minimisation(con, ref):
    """P2 - Remplacer la date de naissance par une tranche d'âge
    et corriger les consentements."""

    # Vérifier si la procédure a déjà été exécutée
    if not colonne_existe(con, "clients", "date_naissance"):
        tracer(con, "P2 date de naissance déjà remplacée", 0)
        tracer(con, "P2 consentements invalides retirés", 0)
        return

    # Récupérer les données
    df = lire(con, "SELECT * FROM clients")

    # Convertir la date de naissance
    df["date_naissance"] = pd.to_datetime(df["date_naissance"])

    # Calculer l'âge exact
    df["age"] = ref.year - df["date_naissance"].dt.year

    anniversaire_non_passe = (
        (df["date_naissance"].dt.month > ref.month) |
        (
            (df["date_naissance"].dt.month == ref.month) &
            (df["date_naissance"].dt.day > ref.day)
        )
    )

    df["age"] = df["age"] - anniversaire_non_passe

    # Définir les tranches d'âge
    bins = [0, 14, 18, 25, 30, 40, 50, 59, float("inf")]

    labels = [
        "Moins de 15 ans",
        "15-18 ans",
        "19-25 ans",
        "26-30 ans",
        "31-40 ans",
        "41-50 ans",
        "51-59 ans",
        "60 ans et plus"
    ]

    df["tranche_age"] = pd.cut(
        df["age"],
        bins=bins,
        labels=labels,
        include_lowest=True
    )

    # Identifier les consentements invalides
    consentements_invalides = (
        (df["age"] < AGE_CONSENTEMENT) |
        (df["consentement_newsletter"] == "") |
        (df["consentement_newsletter"].isna())
    )

    # Exclure les consentements déjà égaux à "non"
    consentements_invalides = consentements_invalides & (
        df["consentement_newsletter"].fillna("") != "non"
    )

    # Compter et corriger les consentements
    nb_consentements = consentements_invalides.sum()

    df.loc[consentements_invalides, "consentement_newsletter"] = "non"

    # Compter les dates de naissance remplacées
    nb_dates = len(df)

    # Supprimer les colonnes inutiles
    df = df.drop(columns=["age", "date_naissance"])

    # Enregistrer les modifications
    ecrire_table(con, df, "clients")

    # Tracer les résultats
    tracer(con, "P2 dates de naissance remplacées", nb_dates)
    tracer(con, "P2 consentements invalides retirés", nb_consentements)


def p3_commentaires(con):
    """P3 · Nettoyer commentaire_conseiller.
    1. Lire les commentaires non vides.
    2. Commentaire contenant un mot de MOTS_SENSIBLES ou MOTS_EXCESSIFS : le vider.
    3. Sinon : remplacer e-mails, téléphones et IBAN par un repère ([téléphone supprimé]…).
    4. Mettre à jour uniquement les lignes qui ont changé.
    5. Tracer les commentaires vidés et les commentaires masqués séparément.
    """

    # Récupérer les commentaires non vides
    df = lire(con, "SELECT id_client, commentaire_conseiller FROM clients WHERE commentaire_conseiller != ''")

    # Initialiser les compteurs
    commentaire_masque = 0
    commentaire_vide = 0

    # Parcourir les commentaires
    for index, ligne in df.iterrows():
        commentaire = ligne["commentaire_conseiller"]
        id_client = ligne["id_client"]
        commentaire_minuscule = commentaire.lower()

        # Vider les commentaires sensibles ou excessifs
        for mot in MOTS_SENSIBLES + MOTS_EXCESSIFS:
            if mot in commentaire_minuscule:
                commentaire = ""
                commentaire_vide += 1
                break

        # Masquer les données personnelles et bancaires
        if commentaire != "":
            commentaire = RE_EMAIL.sub("[e-mail supprimé]", commentaire)
            commentaire = RE_IBAN.sub("[IBAN supprimé]", commentaire)
            commentaire = RE_TEL.sub("[téléphone supprimé]", commentaire)

            # Compter les commentaires masqués
            if commentaire != ligne["commentaire_conseiller"]:
                commentaire_masque += 1

        # Mettre à jour uniquement les commentaires modifiés
        if commentaire != ligne["commentaire_conseiller"]:
            con.execute(
                "UPDATE clients SET commentaire_conseiller = ? WHERE id_client = ?",
                (commentaire, id_client)
            )

    # Tracer les résultats
    tracer(con, "P3 commentaires vidés", commentaire_vide)
    tracer(con, "P3 commentaires masqués", commentaire_masque)


def p4_inactifs(con, ref):
    """P4 · Plus aucune donnée identifiante au-delà de DUREE_CLIENTS_ANS.

    Compatible Snowflake (snowflake-connector-python) et SQLite.

    1. Calculer la date limite avec date_limite(ref, DUREE_CLIENTS_ANS).
    2. Choisir la bonne colonne de date : date_dernier_contact (dernier contact
       émanant de la personne, règle page 2 du brief).
    3. Agréger dans une table anonyme (clients_stats_anonymes) les seules
       statistiques globales utiles à la direction (aucune donnée identifiante).
    4. Supprimer ces fiches de la table clients / CRM_CLIENTS.
    5. Tracer le nombre de fiches anonymisées/supprimées.
    """
    limite = date_limite(ref, DUREE_CLIENTS_ANS)
    is_sqlite = isinstance(con, sqlite3.Connection)
    ph = "?" if is_sqlite else "%s"
    table_clients = "clients" if is_sqlite else "CRM_CLIENTS"

    def executer(requete, parametres=()):
        if is_sqlite:
            return con.execute(requete, parametres)
        cur = con.cursor()
        cur.execute(requete, parametres)
        return cur

    def log_tri(nb):
        if is_sqlite:
            tracer(con, "P4 clients inactifs anonymisés", nb)
        else:
            executer(
                "CREATE TABLE IF NOT EXISTS journal_tri (horodatage VARCHAR, procedure VARCHAR, lignes_modifiees INTEGER)"
            )
            executer(
                f"INSERT INTO journal_tri VALUES ({ph}, {ph}, {ph})",
                (datetime.now().isoformat(timespec="seconds"), "P4 clients inactifs anonymisés", int(nb)),
            )
            print(f"  {'P4 clients inactifs anonymisés':<50} {int(nb):>5} ligne(s)")

    # Création de la table de statistiques anonymes (types compatibles SQLite & Snowflake)
    executer("""
        CREATE TABLE IF NOT EXISTS clients_stats_anonymes (
            date_archivage    VARCHAR,
            departement       VARCHAR,
            tranche_age       VARCHAR,
            canal_acquisition VARCHAR,
            statut            VARCHAR,
            nb_personnes      INTEGER,
            total_achats      INTEGER,
            total_montant_eur FLOAT
        )
    """)

    # Comptage des fiches inactives au-delà de DUREE_CLIENTS_ANS
    nb_inactifs = executer(
        f"SELECT COUNT(*) FROM {table_clients} WHERE date_dernier_contact < {ph}",
        (limite,),
    ).fetchone()[0]

    if nb_inactifs == 0:
        log_tri(0)
        return

    # Compatibilité si P2 (tranche_age) n'a pas encore été exécutée (insensible à la casse Snowflake)
    cur_cols = executer(f"SELECT * FROM {table_clients} LIMIT 0")
    colonnes_existantes = {d[0].lower() for d in cur_cols.description}
    has_tranche_age = "tranche_age" in colonnes_existantes
    col_age = "tranche_age" if has_tranche_age else "'inconnue'"
    group_by_age = ", tranche_age" if has_tranche_age else ""

    # Copie agrégée et irréversible (aucune donnée identifiante)
    executer(
        f"""
        INSERT INTO clients_stats_anonymes (
            date_archivage,
            departement,
            tranche_age,
            canal_acquisition,
            statut,
            nb_personnes,
            total_achats,
            total_montant_eur
        )
        SELECT
            {ph} AS date_archivage,
            SUBSTR(TRIM(code_postal), 1, 2) AS departement,
            {col_age} AS tranche_age,
            canal_acquisition,
            CASE WHEN nb_achats > 0 THEN 'client' ELSE 'prospect' END AS statut,
            COUNT(*) AS nb_personnes,
            SUM(nb_achats) AS total_achats,
            ROUND(SUM(montant_total_eur), 2) AS total_montant_eur
        FROM {table_clients}
        WHERE date_dernier_contact < {ph}
        GROUP BY
            SUBSTR(TRIM(code_postal), 1, 2){group_by_age},
            canal_acquisition,
            CASE WHEN nb_achats > 0 THEN 'client' ELSE 'prospect' END
        """,
        (ref.isoformat(), limite),
    )

    # Suppression définitive des fiches inactives
    cur = executer(
        f"DELETE FROM {table_clients} WHERE date_dernier_contact < {ph}",
        (limite,),
    )
    log_tri(cur.rowcount)


def p5_journal(con, ref):
    """P5 · Journal des connexions.

    1. Supprimer les événements plus anciens que DUREE_JOURNAL_ANS.
    2. Repérer les saisies qui n'auraient jamais dû être enregistrées, et les masquer.
    3. Tracer les deux résultats séparément.
    """
    # Suppression des événements trop anciens
    limite = date_limite(ref, DUREE_JOURNAL_ANS)

    cur = con.execute(
        "DELETE FROM journal_connexions WHERE horodatage < ?",
        (limite,)
    )

    nb_supprimes = cur.rowcount
    tracer(con, "P5 événements trop anciens supprimés", nb_supprimes)

    # Masquage des saisies suspectes
    cur = con.execute("""
        UPDATE journal_connexions
        SET identifiant_saisi = '[MASQUE]'
        WHERE identifiant_saisi NOT LIKE '%@%'
        AND identifiant_saisi NOT IN (
            'admin', 'root', 'test', '[MASQUE]'
        )
    """)

    nb_masques = cur.rowcount
    tracer(con, "P5 saisies masquées", nb_masques)


def p6_pseudonymisation(con, sel):
    """P6 · Recréer la table clients_analyse lue par l'application.

    1. Choisir les colonnes utiles à l'analyse ; aucune colonne directement identifiante.
    2. Remplacer l'e-mail par un pseudonyme HMAC-SHA256 calculé avec sel (voir page 6 du brief).
    3. ecrire_table(con, df, "clients_analyse")
    4. tracer(...)
    """ 
    df = lire(con, """
        SELECT email, nb_achats, tranche_age, montant_total_eur,
               date_dernier_achat, canal_acquisition
        FROM clients
    """)

    def pseudo(email):
        return hmac.new(sel.encode(), email.encode(), hashlib.sha256).hexdigest()[:16]
    df["id_pseudo"]=df["email"].map(pseudo) 
    df = df.drop(columns="email")
    df["statut_client"] = df["nb_achats"].map(
            lambda nombre: "prospect" if nombre == 0 else "client"
    )
    ecrire_table(con,df,"clients_analyse")   
    tracer(con, "P6 table clients_analyse recréée",len(df))
   
# =====================================================================
# Exécution : déjà écrit
# =====================================================================
def main():
    parser = argparse.ArgumentParser(description="Procédures de tri RGPD")
    parser.add_argument("--base", required=True, help="chemin de la base SQLite")
    parser.add_argument("--date", required=True, help="date de référence AAAA-MM-JJ")
    args = parser.parse_args()

    sel = os.environ.get("SEL_PSEUDO")
    if not sel:
        raise SystemExit("Secret SEL_PSEUDO absent de l'environnement : arrêt sans rien modifier.")
    ref = date.fromisoformat(args.date)

    con = sqlite3.connect(args.base)
    # DuckDB : remplacez la ligne ci-dessus par
    #   import duckdb ; con = duckdb.connect(args.base) ; con.begin()
    try:
        print(f"Tri RGPD au {ref} sur {args.base}")
        p1_doublons(con)
        p2_minimisation(con, ref)
        p3_commentaires(con)
        p4_inactifs(con, ref)
        p5_journal(con, ref)
        p6_pseudonymisation(con, sel)
        con.commit()
    except Exception:
        con.rollback()
        print("Erreur : aucune modification enregistrée.")
        raise
    finally:
        con.close()


if __name__ == "__main__":
    main()
