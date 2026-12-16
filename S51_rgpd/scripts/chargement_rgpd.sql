-- ============================================================================
-- Script de chargement des données RGPD (SQLite CLI)
-- Projet : RGPD-Parcoursup (S51)
-- Prérequis : exécuter depuis la racine du dépôt après creation_tables_rgp.sql
--
-- Exemple pour tout recréer depuis zéro (avec sqlite3 CLI) :
--   sqlite3 S51_rgpd/Data/projet_rgpd.db < S51_rgpd/scripts/creation_tables_rgp.sql
--   sqlite3 S51_rgpd/Data/projet_rgpd.db < S51_rgpd/scripts/chargement_rgpd.sql
--
-- Ce script est rejouable : relancer le script vide puis recharge proprement
-- les trois tables avec exactement le même nombre de lignes.
-- ============================================================================

PRAGMA foreign_keys = ON;

-- 1. Nettoyage préalable pour garantir la rejouabilité (ordre inverse des FK)
DELETE FROM journal_connexions;
DELETE FROM utilisateurs;
DELETE FROM clients;

-- ============================================================================
-- 2. Chargement de la table utilisateurs (comptes applicatifs, sans mot de passe)
-- ============================================================================
INSERT INTO utilisateurs (username, display_name) VALUES
    ('loic',      'Loïc'),
    ('diakemba',  'Diakemba'),
    ('helene',    'Hélène'),
    ('emilie',    'Émilie'),
    ('formateur', 'Formateur');

-- ============================================================================
-- 3. Chargement de la table clients depuis S51_rgpd/Data/crm_clients.csv
--    Passage par une table temporaire pour convertir les chaînes vides '' en NULL
--    (indispensable pour respecter la contrainte CHECK sur consentement_newsletter).
-- ============================================================================
DROP TABLE IF EXISTS tmp_clients;
CREATE TEMP TABLE tmp_clients (
    id_client               TEXT,
    civilite                TEXT,
    nom                     TEXT,
    prenom                  TEXT,
    email                   TEXT,
    telephone               TEXT,
    date_naissance          TEXT,
    adresse                 TEXT,
    code_postal             TEXT,
    ville                   TEXT,
    date_creation           TEXT,
    date_dernier_achat      TEXT,
    date_dernier_contact    TEXT,
    nb_achats               TEXT,
    montant_total_eur       TEXT,
    consentement_newsletter TEXT,
    canal_acquisition       TEXT,
    commentaire_conseiller  TEXT
);

.mode csv
.separator ";"
.import --skip 1 S51_rgpd/Data/crm_clients.csv tmp_clients

INSERT INTO clients (
    id_client,
    civilite,
    nom,
    prenom,
    email,
    telephone,
    date_naissance,
    adresse,
    code_postal,
    ville,
    date_creation,
    date_dernier_achat,
    date_dernier_contact,
    nb_achats,
    montant_total_eur,
    consentement_newsletter,
    canal_acquisition,
    commentaire_conseiller
)
SELECT
    TRIM(id_client),
    NULLIF(TRIM(civilite), ''),
    NULLIF(TRIM(nom), ''),
    NULLIF(TRIM(prenom), ''),
    NULLIF(TRIM(email), ''),
    NULLIF(TRIM(telephone), ''),
    NULLIF(TRIM(date_naissance), ''),
    NULLIF(TRIM(adresse), ''),
    NULLIF(TRIM(code_postal), ''),
    NULLIF(TRIM(ville), ''),
    NULLIF(TRIM(date_creation), ''),
    NULLIF(TRIM(date_dernier_achat), ''),
    NULLIF(TRIM(date_dernier_contact), ''),
    CAST(NULLIF(TRIM(nb_achats), '') AS INTEGER),
    CAST(NULLIF(TRIM(montant_total_eur), '') AS REAL),
    NULLIF(TRIM(consentement_newsletter), ''),
    NULLIF(TRIM(canal_acquisition), ''),
    NULLIF(TRIM(commentaire_conseiller), '')
FROM tmp_clients;

DROP TABLE tmp_clients;

-- ============================================================================
-- 4. Chargement de la table journal_connexions depuis S51_rgpd/Data/journal_connexions.csv
--    Rapprochement avec la table utilisateurs via LEFT JOIN :
--    si l'identifiant saisi ne correspond à aucun compte connu, username reste NULL.
-- ============================================================================
DROP TABLE IF EXISTS tmp_journal_connexions;
CREATE TEMP TABLE tmp_journal_connexions (
    id_evenement      TEXT,
    horodatage        TEXT,
    identifiant_saisi TEXT,
    adresse_ip        TEXT,
    resultat          TEXT,
    navigateur        TEXT
);

.mode csv
.separator ";"
.import --skip 1 S51_rgpd/Data/journal_connexions.csv tmp_journal_connexions

INSERT INTO journal_connexions (
    id_evenement,
    horodatage,
    identifiant_saisi,
    adresse_ip,
    resultat,
    navigateur,
    username
)
SELECT
    TRIM(j.id_evenement),
    NULLIF(TRIM(j.horodatage), ''),
    NULLIF(TRIM(j.identifiant_saisi), ''),
    NULLIF(TRIM(j.adresse_ip), ''),
    NULLIF(TRIM(j.resultat), ''),
    NULLIF(TRIM(j.navigateur), ''),
    u.username
FROM tmp_journal_connexions AS j
LEFT JOIN utilisateurs AS u
    ON LOWER(TRIM(j.identifiant_saisi)) = u.username;

DROP TABLE tmp_journal_connexions;

-- ============================================================================
-- 5. Contrôle du nombre de lignes chargées
-- ============================================================================
.mode column
.headers on
SELECT 'clients' AS table_nom, COUNT(*) AS nb_lignes FROM clients
UNION ALL
SELECT 'utilisateurs', COUNT(*) FROM utilisateurs
UNION ALL
SELECT 'journal_connexions', COUNT(*) FROM journal_connexions;
