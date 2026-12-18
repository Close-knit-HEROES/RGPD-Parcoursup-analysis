# 03 · Procédures de tri RGPD

**Groupe :**
**Membres :**
**À remplir : mercredi 16 (étape 11) et jeudi 17 (étapes 13 et 14)**

> Remplissez dans l'ordre. Remplacez chaque `…` par votre réponse.

---

<a id="procedures"></a>

## 1. Les procédures (étape 11)

> Règle appliquée : supprimer / masquer / anonymiser / pseudonymiser / modifier. Soyez précis : quelles colonnes, quelles lignes.

### P1 · Doublons

**Codée par :** Loïc CIPRIOTTI

- Ce que la procédure détecte : Les fiches enregistrées en plusieurs exemplaires pour une même personne physique dans la table clients (40 adresses e-mail en double et 13 doublons sur nom + prénom + date de naissance repérés à l'exploration).
- Critère utilisé pour dire « même personne » : L'adresse email normalisée (minuscules, sans espaces superflus), complétée si besoin par le triplet (nom, prenom, date_naissance) normalisé pour détecter les doublons saisis avec deux adresses e-mail différentes.
- Pourquoi pas le nom et le prénom : Deux personnes physiques distinctes peuvent être homonymes. Utiliser uniquement nom et prenom créerait des faux positifs et entraînerait la suppression à tort de fiches appartenant à des clients différents.
- Quelle fiche on garde, et pourquoi : La fiche la plus récente et la plus riche en historique commercial, en triant par date_dernier_contact décroissante, puis nb_achats décroissant, montant_total_eur décroissant et id_client croissant (pour un tri déterministe et rejouable). On conserve ainsi les informations les plus à jour.
- Règle appliquée : Supprimer les lignes en doublon dans la table clients (toutes les fiches d'un même doublon sauf celle retenue en premier après tri) et enregistrer le nombre de suppressions dans journal_tri
- Justification RGPD : Principe d'exactitude (article 5.1.d du RGPD : maintenir des données exactes et à jour) et principe de minimisation (article 5.1.c : ne pas conserver de copies redondantes). Éliminer les doublons évite également de continuer à solliciter une personne qui aurait retiré son consentement sur une autre fiche.
- Automatique ou manuelle : Automatique (exécutée par le script tri_rgpd.py, avec vérification humaine sur échantillon lors de la validation).
- Fréquence : À chaque import de nouvelles données CRM (et contrôle mensuel en routine), car les doublons apparaissent principalement lors de nouvelles saisies ou d'imports.
- Fonction du script : `p1_doublons`

### P2 · Minimisation

**Codée par :** Diakemba Diaby

- **Ce que la procédure détecte :** les dates de naissance exactes, les consentements à la newsletter des personnes âgées de moins de 15 ans et les consentements non renseignés.
- **Tranches d'âge choisies :** moins de 15 ans, 15–18 ans, 19–25 ans, 26–30 ans, 31–40 ans, 41–50 ans, 51–59 ans et 60 ans et plus.
- **Règle appliquée à la date de naissance :** calculer l'âge à partir de la date de naissance complète et de la date de référence passée en paramètre (14/12/2026). Attribuer une tranche d'âge à chaque personne, puis supprimer la date de naissance originale.
- **Règle appliquée aux consentements :** remplacer les consentements vides et ceux des personnes âgées de moins de 15 ans par « non ».
- **Justification RGPD :** respecter le principe de minimisation des données prévu par l'article 5 du RGPD, en conservant uniquement les informations nécessaires aux analyses de la PME. Cela permet de réduire le risque d'identification des personnes et de respecter les règles de consentement fixées par la PME.
- **Automatique ou manuelle :** automatique.
- **Fréquence :** à chaque import de nouvelles données.
- **Fonction du script :** `p2_minimisation`

### P3 · Commentaires

**Codée par :** Diakemba Diaby

- **Ce qui est masqué (et le motif utilisé) :**
  - Les adresses e-mail : expression régulière détectant une adresse contenant un @ suivi d'un nom de domaine et d'une extension.
  - Les numéros de téléphone : expression régulière détectant les numéros français commençant par 0 ou +33, avec ou sans espaces, points ou tirets.
  - Les IBAN français : expression régulière détectant les IBAN commençant par FR, suivis de deux chiffres de contrôle et des caractères correspondant aux coordonnées bancaires.

  Les données détectées sont remplacées par les repères suivants :
  - `[e-mail supprimé]`
  - `[téléphone supprimé]`
  - `[IBAN supprimé]`

- **Ce qui est supprimé (et la liste de mots utilisée) :** les commentaires contenant des données sensibles ou des jugements sur les clients sont entièrement vidés.

  Liste des mots-clés réellement utilisés dans le script :
  - Santé : enceinte, arrêt maladie, malvoyante, chimiothérapie, diabétique.
  - Religion : shabbat, pratiquant, ramadan.
  - Appartenance syndicale : délégué syndical.
  - Opinions politiques : militant écologiste.
  - Jugements sur les clients : désagréable, à éviter, mauvais payeur, se méfier, pénible, revendicatif, radin, ne vaut pas la peine.

  Cette liste a été définie à partir de l'exploration des commentaires du fichier CRM.

  La recherche est effectuée sans distinction entre les majuscules et les minuscules.

  La détection repose sur la présence de mots-clés et ne tient pas compte du contexte complet des phrases.

- **Pourquoi masquer dans un cas et supprimer dans l'autre :** le masquage permet de retirer les coordonnées personnelles et bancaires tout en conservant les informations utiles à la relation client. La suppression complète des commentaires contenant des données sensibles ou des jugements permet d'éviter de conserver des informations non nécessaires et potentiellement discriminatoires.
- **Justification RGPD :** respecter le principe de minimisation des données prévu par l'article 5 du RGPD ainsi que les restrictions relatives au traitement des données sensibles prévues par l'article 9 du RGPD.
- **Automatique ou manuelle :** automatique.
- **Fréquence :** à chaque import de nouvelles données afin de contrôler les nouveaux commentaires.
- **Fonction du script :** `p3_commentaires`

### P4 · Clients et prospects inactifs

**Codée par :** Loïc CIPRIOTTI

- **Colonne de date utilisée, et pourquoi celle-ci :** date_dernier_contact, car elle indique le dernier contact émanant du client ou du prospect (achat, demande de devis, appel entrant ; une relance de la PME ne compte pas). Contrairement à date_creation (trop ancienne pour un client toujours actif) ou date_dernier_achat (vide pour les prospects et ignorant les échanges sans achat), elle correspond exactement au point de départ fixé par la PME.
- **Date limite calculée pour le 14/12/2026 :** 2023-12-14 (14/12/2023), calculée dynamiquement par date_limite(ref, DUREE_CLIENTS_ANS) avec DUREE_CLIENTS_ANS = 3. Toute fiche dont date_dernier_contact < '2023-12-14' dépasse la durée de conservation (369 fiches dans le CSV brut avant dédoublonnage P1).
- **Ce qui est supprimé :** Toutes les lignes de la table clients (ou CRM_CLIENTS) ayant date_dernier_contact < '2023-12-14', supprimant définitivement l'ensemble des données directement et indirectement identifiantes de ces personnes inactives (id_client, nom, prenom, email, telephone, adresse, code_postal, ville, commentaire_conseiller, etc.).
- **Ce qui est conservé, sous quelle forme :** Avant suppression, les fiches inactives sont agrégées dans la table clients_stats_anonymes avec les colonnes : date_archivage, departement (2 premiers caractères du code_postal), tranche_age (issue de P2), canal_acquisition, statut (client si nb_achats > 0, sinon prospect), nb_personnes (COUNT(*)), total_achats (SUM(nb_achats)) et total_montant_eur (ROUND(SUM(montant_total_eur), 2)). Le compteur de fiches supprimées est enregistré dans journal_tri.
- **Pourquoi ce qui est conservé est réellement anonyme :** Aucun identifiant direct, indirect individuel ou pseudonyme n'est conservé dans clients_stats_anonymes et les fiches sources sont supprimées : l'opération est irréversible et ne permet pas de remonter à une personne précise. *(Point de vigilance à vérifier en étape 13 : s'assurer de l'absence de cellules agrégées à effectif unique susceptibles de permettre une ré-identification par recoupement, ou regrouper davantage si besoin).*
- **Justification RGPD :** Principe de limitation de la conservation (article 5.1.e du RGPD) et principe de minimisation (article 5.1.c), tout en préservant les statistiques globales demandées par la direction grâce à l'anonymisation (considérant 26 du RGPD).
- **Automatique ou manuelle :** Automatique (exécutée par scripts/tri_rgpd.py), avec contrôle humain des comptages dans journal_tri lors des vérifications périodiques.
- **Fréquence :** Mensuelle (à harmoniser avec le groupe à l'étape 14) et lors d'imports historiques, la non-conformité apparaissant avec l'écoulement du temps au-delà de 3 ans.
- **Fonction du script :** p4_inactifs

### P5 · Journal des connexions

**Codée par :** Emilie Farah

- Ce qui est supprimé : toutes les lignes du journal
  dont l'horodatage est strictement inférieur à la date
  de référence moins un an.

  La date de référence est passée en paramètre au script.

  Pour le 14/12/2026, la date limite est le 14/12/2025.
  L'exploration a identifié 1 950 événements à supprimer
  et 1 322 événements à conserver.

- Ce qui est masqué, et comment vous le détectez :
  les saisies susceptibles de contenir un mot de passe
  dans la colonne identifiant_saisi.

  Pour le CSV fourni, la détection combine deux conditions :
  absence du caractère @ et exclusion des identifiants
  génériques admin, root et test.

  Les valeurs suspectes sont remplacées par [MASQUE].
  Les valeurs déjà masquées sont exclues de la détection
  afin de garantir l'idempotence de la procédure.

  L'exploration a identifié 12 saisies suspectes,
  dont 3 restent après suppression des événements trop anciens.

  Cette règle est heuristique : elle ne garantit pas
  la détection de tous les mots de passe et peut produire
  des faux positifs.

- Ce qui est conservé malgré tout, et pourquoi (sécurité) :
  les événements dont l'horodatage est supérieur ou égal
  à la date limite de conservation.

  Les identifiants d'événements, les horodatages,
  les adresses IP, les résultats et les navigateurs
  sont conservés, ainsi que les informations d'identification
  nécessaires après masquage des saisies suspectes.

  Ces informations permettent de conserver la traçabilité
  des tentatives de connexion réussies et échouées
  et de faciliter la détection des incidents de sécurité.

- Justification RGPD : respect des principes de limitation
  de la conservation, de minimisation des données et
  de protection des informations confidentielles.
  Application de la durée de conservation d'un an
  fixée dans le brief.

- Automatique ou manuelle : automatique pour la suppression
  des événements trop anciens et le masquage des saisies
  suspectes, avec contrôle humain des faux positifs
  et des anomalies non détectées.

- Fréquence : quotidienne pour appliquer régulièrement
  la durée maximale de conservation.
  Masquage préventif dès la journalisation des nouvelles
  tentatives de connexion dans l'application.

- Fonction du script : `p5_journal`

- Statut : procédure implémentée et testée isolément avec le
  14/12/2026 comme date de référence.
  Premier passage : 1 950 événements supprimés, 1 322 conservés
  et 3 saisies masquées parmi les événements conservés.
  Second passage à la même date : 0 suppression et 0 nouveau masquage.

### P6 · Table d'analyse pseudonymisée

**Codée par :** Emilie Farah

- Colonnes gardées :
  - id_pseudo : identifiant pseudonymisé du client.
  - tranche_age : calculée lors de la procédure P2.
  - nb_achats : nombre d'achats.
  - montant_total_eur : montant total des achats.
  - date_dernier_achat : analyse de l'ancienneté des achats,
    avec une précision limitée aux besoins des analyses.
  - canal_acquisition : origine du client.
  - statut_client : client ou prospect, calculé à partir
    du nombre d'achats.

- Colonnes retirées : id_client en clair, civilite, nom,
  prenom, email, telephone, date_naissance, adresse,
  code_postal, ville, date_creation, date_dernier_contact,
  consentement_newsletter et commentaire_conseiller.

- Méthode de pseudonymisation : utilisation de HMAC-SHA256
  sur l’adresse e-mail du client avec une clé secrète.
  Le résultat est conservé dans `id_pseudo`, puis la colonne
  `email` est retirée avant l’écriture de `clients_analyse`.

- Où est rangé le secret : dans le fichier .env,
  avec la variable SEL_PSEUDO, ou dans st.secrets
  pour l'environnement de déploiement.
  Le secret ne doit jamais être versionné dans Git.

- Cette table est-elle anonyme ? Pourquoi :
  non, elle est pseudonymisée.
  Une correspondance peut être retrouvée en recalculant
  les pseudonymes à partir des identifiants d'origine
  et de la clé secrète.
  Elle contient donc toujours des données personnelles.

- Quelle page de l'application lit cette table :
  une future page Streamlit dédiée aux statistiques CRM.
  Cette page utilisera uniquement la table d'analyse
  pseudonymisée, sans accéder aux coordonnées des clients.

- Fréquence : après chaque import et après l'exécution
  des procédures de nettoyage et de tri du CRM.

- Fonction du script : `p6_pseudonymisation`

- Statut : procédure implémentée et testée sur des données fictives.
  Les tests vérifient que la colonne `email` est retirée,
  que `id_pseudo` comporte 16 caractères et que les statuts
  `client` et `prospect` sont correctement attribués.
  Pour une même adresse e-mail et une même clé, le pseudonyme
  reste identique entre deux exécutions.

---

<a id="preuves"></a>

## 2. Preuves (étape 13)


### Test complet des procédures P1 à P6

#### Conditions du test

- Date d'exécution : 17/12/2026.
- Base de test temporaire : SQLite.
- Sources : `crm_clients.csv` et `journal_connexions.csv`.
- Données initiales : 1 245 fiches CRM et 3 272 événements.
- Date de référence : 14/12/2026.
- Version du script testée : commit `d3f2748`.
- Deux passages successifs sur la même base.
- Utilisation d'une clé fictive de pseudonymisation via `SEL_PSEUDO`.

Commande exécutée depuis le notebook `nettoyage_crm.ipynb` :

```bash
python tri_rgpd.py --base "<chemin vers rgpd_test.sqlite>" --date 2026-12-14
```

#### Résultats du premier passage

| Procédure | Action | Nombre |
|---|---|---:|
| P1 | Doublons supprimés | 45 |
| P2 | Dates de naissance remplacées | 1 200 |
| P2 | Consentements invalides retirés | 132 |
| P3 | Commentaires vidés | 54 |
| P3 | Commentaires masqués | 174 |
| P4 | Fiches inactives traitées | 357 |
| P5 | Événements trop anciens supprimés | 1 950 |
| P5 | Saisies masquées | 3 |
| P6 | Lignes dans clients_analyse | 843 |

Code de sortie : 0.

#### Résultats du second passage

| Procédure | Action | Nombre |
|---|---|---:|
| P1 | Doublons supplémentaires supprimés | 0 |
| P2 | Nouvelles modifications des dates de naissance | 0 |
| P2 | Consentements invalides retirés | 0 |
| P3 | Commentaires vidés | 0 |
| P3 | Commentaires masqués | 0 |
| P4 | Fiches inactives traitées | 0 |
| P5 | Événements trop anciens supprimés | 0 |
| P5 | Saisies masquées | 0 |
| P6 | Lignes dans clients_analyse recréée | 843 |

Code de sortie : 0.

#### Vérification de la rejouabilité

Le second passage ne déclenche aucune nouvelle modification
pour les procédures P1 à P5.

La procédure P6 recrée la table d'analyse avec le même
nombre de lignes : 843.

#### Contrôle de la table clients_analyse

La table contient les sept colonnes attendues :

- `nb_achats`
- `tranche_age`
- `montant_total_eur`
- `date_dernier_achat`
- `canal_acquisition`
- `id_pseudo`
- `statut_client`

Les noms, prénoms, adresses e-mail, numéros de téléphone
et identifiants CRM d'origine sont absents du schéma.

#### Vérification dans Streamlit

La page Statistiques CRM a été testée en local :

- Clients : 774.
- Prospects : 69.
- Total des fiches : 843.
- Total des achats : 513 319,39 €.

Les statistiques affichées sont agrégées.

#### Extrait du journal_tri

| Horodatage | Procédure | Lignes |
|---|---|---:|
| 2026-12-17T15:06:47 | P5 événements supprimés | 1 950 |
| 2026-12-17T15:06:47 | P5 saisies masquées | 3 |
| 2026-12-17T15:06:47 | P6 table recréée | 843 |
| 2026-12-17T15:14:53 | P5 événements supprimés | 0 |
| 2026-12-17T15:14:53 | P5 saisies masquées | 0 |
| 2026-12-17T15:14:53 | P6 table recréée | 843 |

#### Contrôles complémentaires P5 et P6 (18/12/2026)

Contrôles SQL réalisés en lecture seule sur la base SQLite
issue des deux passages du script, avec le 14/12/2026
comme date de référence.

**P5 - Journal des connexions**

- Nombre d'événements conservés : 1 322.
- Événements antérieurs au 14/12/2025 : 0.
- Horodatages nuls ou non interprétables : 0.
- Saisies remplacées par [MASQUE] : 3.
- Saisies suspectes restantes selon la règle P5 : 0.
- Identifiants contenant un @ : 1 298.

**P6 - Table d'analyse pseudonymisée**

- Nombre de lignes : 843.
- Nombre de colonnes : 7.
- Colonnes conservées : nb_achats, tranche_age,
  montant_total_eur, date_dernier_achat,
  canal_acquisition, id_pseudo et statut_client.
- Absence de colonnes contenant le nom, le prénom,
  l'e-mail, le téléphone ou l'identifiant client d'origine.

Les contrôles SQL confirment les résultats attendus.
La vérification humaine exhaustive des faux positifs
et des oublis reste à réaliser.

#### Limites du test complet

- Les contrôles manuels sur échantillons, les faux positifs
  et les oublis restent à documenter pour ce test complet.
- La stabilité du nombre de lignes ne garantit pas à elle
  seule l'identité de toutes les valeurs entre les passages.
- La compatibilité avec Snowflake reste à vérifier.
- La configuration SQLite dans l'environnement Streamlit
  commun reste à confirmer.

Les résultats des tests individuels ci-dessous sont
conservés séparément, car leurs conditions d'exécution
diffèrent de celles du test complet.

### Conditions des tests locaux P2 et P3

- Base de test temporaire : SQLite (`/tmp/test_rgpd.db`).
- Source : `crm_clients.csv`.
- Nombre de lignes importées : 1 245.
- Date de référence : 14/12/2026.
- Nombre de passages : deux par procédure.
- Objectif : vérifier le fonctionnement des procédures et leur rejouabilité.

Les procédures P2 et P3 ont été testées séparément, sans exécuter au préalable la procédure P1 de suppression des doublons.

Les résultats peuvent donc différer de ceux obtenus lors de l'exécution collective des procédures P1 à P6.

La compatibilité avec Snowflake reste à vérifier lors des tests collectifs.

### Sorties des tests locaux P2 et P3

**P2 — Premier passage :**

```text
P2 dates de naissance remplacées       1245 ligne(s)
P2 consentements invalides retirés      141 ligne(s)
```

**P2 — Second passage :**

```text
P2 date de naissance déjà remplacée       0 ligne(s)
P2 consentements invalides retirés        0 ligne(s)
```

**P3 — Premier passage :**

```text
P3 commentaires vidés                    54 ligne(s)
P3 commentaires masqués                 176 ligne(s)
```

**P3 — Second passage :**

```text
P3 commentaires vidés                     0 ligne(s)
P3 commentaires masqués                   0 ligne(s)
```

### Contrôle par procédure

Contrôle par procédure (avant → après, échantillon vérifié, faux positifs, oublis) :

- **P1** · avant : … · après : … · échantillon : … · faux positifs : … · oublis : …

- **P2 · Minimisation**
  - Avant :
    - 1 245 dates de naissance exactes.
    - 136 consentements non renseignés.
    - 12 personnes âgées de moins de 15 ans, dont 5 ayant un consentement à « oui ».

  - Après :
    - 1 245 dates de naissance remplacées par des tranches d'âge.
    - Suppression de la colonne `date_naissance`.
    - Ajout de la colonne `tranche_age`.
    - 141 consentements corrigés.
    - Aucun consentement vide restant.
    - Aucun consentement à « oui » pour les personnes âgées de moins de 15 ans.

  - Répartition des tranches d'âge après traitement :

    | Tranche d'âge   | Nombre de personnes |
    | --------------- | ------------------: |
    | Moins de 15 ans |                  12 |
    | 15–18 ans       |                   0 |
    | 19–25 ans       |                 129 |
    | 26–30 ans       |                  94 |
    | 31–40 ans       |                 182 |
    | 41–50 ans       |                 175 |
    | 51–59 ans       |                 187 |
    | 60 ans et plus  |                 466 |
    | **Total**       |           **1 245** |

  - Échantillons vérifiés :
    - 10 consentements modifiés.
    - 10 consentements non modifiés.
    - 10 âges comparés aux tranches d'âge attribuées.

  - Faux positifs : aucun détecté dans les échantillons vérifiés.
  - Oublis : aucun consentement invalide détecté après traitement selon les critères retenus.
  - Second passage : aucune nouvelle modification.

- **P3 · Commentaires**
  - Avant :
    - 792 commentaires vides.
    - 54 commentaires contenant des données sensibles ou des jugements détectés par les mots-clés.
    - 176 commentaires nécessitant un masquage.

  - Après :
    - 846 commentaires vides.
    - 54 commentaires entièrement vidés.
    - 176 commentaires masqués.
    - 64 commentaires contenant le repère `[e-mail supprimé]`.
    - 100 commentaires contenant le repère `[téléphone supprimé]`.
    - 12 commentaires contenant le repère `[IBAN supprimé]`.

  - Échantillons examinés :
    - 10 commentaires modifiés.
    - 10 commentaires non modifiés.

  - Faux positifs : aucune anomalie signalée lors des contrôles réalisés. La comparaison avant/après des commentaires modifiés reste à compléter si nécessaire.
  - Oublis : aucun e-mail, téléphone, IBAN ou mot-clé restant détecté par les expressions régulières et les listes utilisées.
  - Second passage : aucun nouveau commentaire vidé ou masqué.

- **P4** · avant : … · après : … · échantillon : … · faux positifs : … · oublis : …

- **P5** · Avant : 3 272 événements dans le journal.
  Après le premier passage : 1 322 événements conservés,
  1 950 supprimés et 3 saisies masquées parmi les événements conservés.
  Second passage à la même date : 0 suppression et 0 nouveau masquage.
  Contrôle manuel des faux positifs et des oublis : à documenter.

- **P6** · Deux cas testés sur des données fictives, avec une ligne
  produite par cas. La sortie ne contient ni e-mail, ni nom, ni prénom,
  ni téléphone, ni identifiant client d’origine. Le pseudonyme comporte
  16 caractères et reste stable pour le même e-mail et la même clé.
  Les statuts « client » et « prospect » ont été vérifiés.

Extrait de la table `journal_tri` après les deux passages :

Voir la section « Test complet des procédures P1 à P6 »,
sous-section « Extrait du journal_tri ».

### Ce que votre script ne détecte pas encore, et ce que vous proposez

- **P2 :**
  - Les dates de naissance manquantes ou invalides n'ont pas été testées.
  - La procédure ne contrôle plus les consentements si la colonne `date_naissance` a déjà été supprimée.
  - Proposition : contrôler la validité des dates et des consentements lors des nouveaux imports et ajouter des tests sur les cas particuliers.

- **P3 :**
  - Les expressions régulières ne couvrent pas tous les formats possibles d'adresses e-mail, de numéros de téléphone et d'IBAN.
  - La liste de mots-clés ne permet pas de détecter toutes les données sensibles ou tous les jugements.
  - La recherche par mots-clés ne tient pas compte du contexte et peut entraîner des suppressions injustifiées.
  - Proposition : enrichir progressivement les expressions régulières et les listes de mots-clés, et effectuer des contrôles humains réguliers sur des échantillons de commentaires.

- **P5 :**
  - Le masquage automatique ne garantit pas la détection
    de tous les identifiants personnels saisis.
  - Proposition : contrôler régulièrement des échantillons
    du journal et adapter les règles de masquage.

- **P6 :**
  - La pseudonymisation ne constitue pas une anonymisation.
  - La stabilité du pseudonyme dépend notamment de la clé
    utilisée et de l'adresse e-mail.
  - La stabilité du nombre de lignes entre deux passages
    ne garantit pas l'identité de toutes les valeurs.
  - Proposition : comparer le contenu de la table entre
    deux exécutions, protéger la clé de pseudonymisation
    et limiter les droits d'accès à la table d'analyse.

---

<a id="planification"></a>


## 3. Planification (étape 14)

### À chaque import de nouvelles données

- P1 : détecter et supprimer les doublons.
- P2 : appliquer les règles de minimisation.
- P3 : contrôler et nettoyer les commentaires.
- P4 : traiter les fiches inactives lors des imports historiques.
- P6 : recréer la table d'analyse pseudonymisée après le tri CRM.

### En routine

- Chaque jour : exécuter P5 pour supprimer les événements de connexion dépassant la durée de conservation prévue.
- Chaque mois : exécuter P1 et P4 pour contrôler les doublons et les fiches inactives.
- Après toute modification du CRM par les procédures de tri : actualiser la table d'analyse avec P6.

### Contrôles manuels et validation

- Vérifier les résultats des procédures sur des échantillons.
- Rechercher les éventuels faux positifs et oublis.
- Contrôler les masquages réalisés par P5.
- Vérifier que la sortie P6 contient uniquement les colonnes attendues.
- Consulter le journal_tri pour contrôler les traitements réalisés.
- Documenter les anomalies et les corrections apportées.

### Gestion des erreurs

- Vérifier le code de sortie du script.
- Identifier la procédure concernée en cas d'échec.
- Corriger l'erreur avant de relancer le traitement.
- Conserver le secret de pseudonymisation hors du dépôt Git.

Le responsable des contrôles et la personne à prévenir en cas
d'échec restent à désigner collectivement.
