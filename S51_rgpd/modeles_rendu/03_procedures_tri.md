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

- **Ce qui est supprimé (et la liste de mots utilisée) :** les commentaires contenant des données sensibles ou des jugements sur les clients sont entièrement vidés.

  Liste provisoire des mots-clés :
  - Santé : grossesse, enceinte, maladie, handicap, malvoyante, arrêt maladie.
  - Religion : religion, musulman, chrétien, catholique, ramadan.
  - Appartenance syndicale : syndicat, syndicaliste, délégué syndical.
  - Opinions politiques : parti politique, militant, vote.
  - Jugements sur les clients : désagréable, pénible, à éviter, agressif.

  Cette liste sera vérifiée et ajustée lors de la programmation et des tests afin de limiter les suppressions injustifiées et les oublis.

- **Pourquoi masquer dans un cas et supprimer dans l'autre :** le masquage permet de retirer les coordonnées personnelles et bancaires tout en conservant les informations utiles à la relation client. La suppression complète des commentaires contenant des données sensibles ou des jugements permet d'éviter de conserver des informations non nécessaires et potentiellement discriminatoires.
- **Justification RGPD :** respecter le principe de minimisation des données prévu par l'article 5 du RGPD ainsi que les restrictions relatives au traitement des données sensibles prévues par l'article 9 du RGPD.
- **Automatique ou manuelle :** automatique.
- **Fréquence :** à chaque import de nouvelles données afin de contrôler les nouveaux commentaires.
- **Fonction du script :** `p3_commentaires`

### P4 · Clients et prospects inactifs

**Codée par :** …

- Colonne de date utilisée, et pourquoi celle-ci : …
- Date limite calculée pour le 14/12/2026 : …
- Ce qui est supprimé : …
- Ce qui est conservé, sous quelle forme : …
- Pourquoi ce qui est conservé est réellement anonyme : …
- Justification RGPD : …
- Automatique ou manuelle : …
- Fréquence : …
- Fonction du script : `p4_inactifs`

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

Commande exécutée : …

Sortie du premier passage (copiez-la) :

```
…
```

Sortie du second passage (copiez-la) :

```
…
```

Contrôle par procédure (avant → après, échantillon vérifié, faux positifs, oublis) :

- **P1** · avant : … · après : … · échantillon : … · faux positifs : … · oublis : …
- **P2** · avant : … · après : … · échantillon : … · faux positifs : … · oublis : …
- **P3** · avant : … · après : … · échantillon : … · faux positifs : … · oublis : …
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

```
…
```

Ce que votre script ne détecte pas encore, et ce que vous proposez :

- …

---

<a id="planification"></a>

## 3. Planification (étape 14)

- À chaque import de nouvelles données, on lance : P6 à la fin
  du tri CRM, après P2 qui calcule la tranche d’âge.
- En routine, on lance : P5 chaque jour pour supprimer les
  événements de connexion qui dépassent la durée d’un an
  prévue par le brief.
- Ce qui reste manuel, qui le fait, comment c’est validé :
  vérifier sur un échantillon les masquages P5 et contrôler
  que la sortie P6 contient uniquement les colonnes attendues.
  La personne chargée de ces contrôles reste à désigner.
- Qui est prévenu si le script échoue : à confirmer avec le groupe.