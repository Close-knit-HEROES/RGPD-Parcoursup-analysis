CREATE TABLE IF NOT EXISTS clients (
    id_client               TEXT PRIMARY KEY,
    civilite                TEXT CHECK (civilite IN ('M.', 'Mme')),
    nom                     TEXT,
    prenom                  TEXT,
    email                   TEXT,
    telephone               TEXT,
    date_naissance          TEXT,
    adresse                 TEXT,
    code_postal             TEXT,
    ville                   TEXT,
    date_creation           DATE,
    date_dernier_achat      DATE,
    date_dernier_contact    DATE,
    nb_achats               INTEGER CHECK (nb_achats >= 0) DEFAULT 0,
    montant_total_eur       REAL CHECK (montant_total_eur >= 0) DEFAULT 0,
    consentement_newsletter TEXT CHECK (consentement_newsletter IN ('oui', 'non') OR consentement_newsletter IS NULL),
    canal_acquisition       TEXT,
    commentaire_conseiller  TEXT
);

CREATE TABLE IF NOT EXISTS utilisateurs (
    username                TEXT PRIMARY KEY,
    display_name            TEXT
);

CREATE TABLE IF NOT EXISTS journal_connexions (
    id_evenement            TEXT PRIMARY KEY,
    horodatage              TIMESTAMP,
    identifiant_saisi       TEXT,
    adresse_ip              TEXT,
    resultat                TEXT CHECK (resultat IN ('succes', 'echec')),
    navigateur              TEXT,
    username                TEXT,
    FOREIGN KEY (username)
        REFERENCES utilisateurs (username)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);