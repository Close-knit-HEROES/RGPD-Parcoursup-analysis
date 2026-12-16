# MPD — Modèle Physique de Données (SQLite)

Traduction physique du [MCD](mcd_rgpd.md) correspondant au dictionnaire des données de [01_documentation_base.md](01_documentation_base.md).

## Schéma physique

```mermaid
erDiagram
    utilisateurs |o--o{ journal_connexions : "username (FK nullable)"

    clients {
        TEXT id_client PK "PRIMARY KEY"
        TEXT civilite "NOT NULL, CHECK IN ('M.', 'Mme')"
        TEXT nom
        TEXT prenom
        TEXT email
        TEXT telephone
        TEXT date_naissance
        TEXT adresse
        TEXT code_postal
        TEXT ville
        DATE date_creation
        DATE date_dernier_achat "NULL autorisé"
        DATE date_dernier_contact
        INTEGER nb_achats "CHECK >= 0, DEFAULT 0"
        REAL montant_total_eur "CHECK >= 0, DEFAULT 0"
        TEXT consentement_newsletter "CHECK IN ('oui', 'non') OR NULL"
        TEXT canal_acquisition
        TEXT commentaire_conseiller "NULL autorisé"
    }

    utilisateurs {
        TEXT username PK "PRIMARY KEY"
        TEXT display_name "NOT NULL"
        TEXT role "NOT NULL, DEFAULT 'user'"
    }

    journal_connexions {
        TEXT id_evenement PK "PRIMARY KEY"
        TIMESTAMP horodatage "NOT NULL"
        TEXT identifiant_saisi "NOT NULL"
        TEXT adresse_ip
        TEXT resultat "NOT NULL, CHECK IN ('succes', 'echec')"
        TEXT navigateur
        TEXT username FK "REFERENCES utilisateurs(username), NULL autorisé"
    }
```

## Détail des tables et contraintes

### 1. Table `clients` (source : `Data/crm_clients.csv` — 1 245 lignes)

| Colonne | Type SQL | Clé | Contraintes |
| :--- | :--- | :--- | :--- |
| `id_client` | `TEXT` | **PK** | `PRIMARY KEY` |
| `civilite` | `TEXT` | | `NOT NULL`, `CHECK (civilite IN ('M.', 'Mme'))` |
| `nom` | `TEXT` | | |
| `prenom` | `TEXT` | | |
| `email` | `TEXT` | | *(pas de `UNIQUE` : doublons présents dans le CSV brut, traités en P1)* |
| `telephone` | `TEXT` | | |
| `date_naissance` | `TEXT` | | Format `AAAA-MM-JJ` (remplacée par `tranche_age` en P2) |
| `adresse` | `TEXT` | | |
| `code_postal` | `TEXT` | | `TEXT` pour conserver les zéros initiaux (ex. `02100`) |
| `ville` | `TEXT` | | |
| `date_creation` | `DATE` | | |
| `date_dernier_achat` | `DATE` | | `NULL` autorisé (173 prospects) |
| `date_dernier_contact` | `DATE` | | |
| `nb_achats` | `INTEGER` | | `CHECK (nb_achats >= 0)`, `DEFAULT 0` |
| `montant_total_eur` | `REAL` | | `CHECK (montant_total_eur >= 0)`, `DEFAULT 0` |
| `consentement_newsletter` | `TEXT` | | `CHECK (consentement_newsletter IN ('oui', 'non') OR consentement_newsletter IS NULL)` |
| `canal_acquisition` | `TEXT` | | |
| `commentaire_conseiller` | `TEXT` | | `NULL` autorisé |

### 2. Table `utilisateurs` (source : `st.secrets` via `auth.py`)

| Colonne | Type SQL | Clé | Contraintes |
| :--- | :--- | :--- | :--- |
| `username` | `TEXT` | **PK** | `PRIMARY KEY` |
| `display_name` | `TEXT` | | `NOT NULL` |
| `role` | `TEXT` | | `NOT NULL`, `DEFAULT 'user'` |

### 3. Table `journal_connexions` (source : `Data/journal_connexions.csv` — 3 272 lignes)

| Colonne | Type SQL | Clé | Contraintes |
| :--- | :--- | :--- | :--- |
| `id_evenement` | `TEXT` | **PK** | `PRIMARY KEY` |
| `horodatage` | `TIMESTAMP` | | `NOT NULL` |
| `identifiant_saisi` | `TEXT` | | `NOT NULL` |
| `adresse_ip` | `TEXT` | | `NULL` autorisé |
| `resultat` | `TEXT` | | `NOT NULL`, `CHECK (resultat IN ('succes', 'echec'))` |
| `navigateur` | `TEXT` | | `NULL` autorisé |
| `username` | `TEXT` | **FK** | `REFERENCES utilisateurs(username) ON DELETE SET NULL ON UPDATE CASCADE`, `NULL` autorisé si identifiant inconnu |
