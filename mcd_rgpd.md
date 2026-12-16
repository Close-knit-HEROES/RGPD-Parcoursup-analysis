# MCD — Modèle Conceptuel de Données (MERISE)

Modèle conceptuel des nouvelles entités RGPD ajoutées au projet (`crm_clients.csv`, comptes de l'application Streamlit, `journal_connexions.csv`).

## Schéma conceptuel

```mermaid
erDiagram
    UTILISATEUR ||--o{ CONNEXION : "effectue (0,N / 0,1)"

    CLIENT {
        string id_client PK "Identifiant unique du client"
        string civilite "Civilité (M. / Mme)"
        string nom "Nom de famille"
        string prenom "Prénom"
        string email "Adresse e-mail"
        string telephone "Numéro de téléphone"
        date date_naissance "Date de naissance"
        string adresse "Adresse postale"
        string code_postal "Code postal"
        string ville "Ville"
        date date_creation "Date de création de la fiche"
        date date_dernier_achat "Date du dernier achat"
        date date_dernier_contact "Date du dernier contact entrant"
        int nb_achats "Nombre total d'achats (0 = prospect)"
        float montant_total_eur "Montant cumulé des achats (€)"
        string consentement_newsletter "Consentement newsletter (oui / non)"
        string canal_acquisition "Canal d'acquisition"
        string commentaire_conseiller "Notes libres des conseillers"
    }

    UTILISATEUR {
        string username PK "Identifiant unique du compte"
        string display_name "Nom affiché dans l'application"
        string role "Rôle attribué au compte"
    }

    CONNEXION {
        string id_evenement PK "Identifiant unique de la tentative"
        datetime horodatage "Date et heure de la tentative"
        string identifiant_saisi "Identifiant saisi à la connexion"
        string adresse_ip "Adresse IP de la tentative"
        string resultat "Résultat (succes / echec)"
        string navigateur "Navigateur / OS ou client HTTP"
    }
```

> Note sur la notation Mermaid : la relation optionnelle côté `CONNEXION` est représentée ci-dessous en détail ; en notation MERISE, l'association **EFFECTUER** porte les cardinalités :
> - **UTILISATEUR** `(0,N)` —— *EFFECTUER* —— `(0,1)` **CONNEXION**

## Règles de gestion

1. **Entité `CLIENT`** (`id_client`) : regroupe les clients et prospects (`nb_achats = 0`) issus du CRM. Elle est indépendante des tables Parcoursup/Bac et des comptes internes de l'application (les clients ne se connectent pas à l'outil d'analyse).
2. **Entité `UTILISATEUR`** (`username`) : regroupe les comptes configurés dans `st.secrets` pour l'authentification de l'application Streamlit. Les empreintes de mots de passe ne sont jamais stockées dans cette table.
3. **Entité `CONNEXION`** (`id_evenement`) : trace chaque tentative d'authentification (succès ou échec).
4. **Association `UTILISATEUR` — `CONNEXION`** :
   - Un utilisateur peut effectuer **0 ou plusieurs** tentatives de connexion → `(0,N)`.
   - Une tentative de connexion correspond à **0 ou 1** utilisateur connu → `(0,1)`.
   - Une tentative avec un identifiant inconnu est conservée sans rattachement (`username` à `NULL`), sans créer de compte fictif.
