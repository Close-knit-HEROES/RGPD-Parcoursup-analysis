# 04 · Note de veille réglementaire

**Groupe :**
**Membres :**
**À remplir : jeudi 17 après-midi (étape 15)**
**Thématique : les règles de la PME sont-elles conformes, et où sont hébergées nos données ?**

> Cette note est lue par la direction. Phrases courtes, titres clairs, liens explicites.

---

## 1. Sources

> Au moins 4 sources, dont la CNIL. Copiez le bloc pour chaque source.

**Source 1**

- Titre et lien : [Recommandation relative aux mesures de journalisation](https://www.cnil.fr/fr/la-cnil-publie-une-recommandation-relative-aux-mesures-de-journalisation)
- Auteur ou organisme : CNIL.
- Date de publication : 18 novembre 2021.
- Pourquoi elle est fiable : recommandation officielle de l’autorité française de protection des données.
- Confirmée par quelle autre source : le guide de sécurité de la CNIL (source 2) reprend la durée standard de six mois à un an.

**Source 2**

- Titre et lien : [Sécurité — Tracer les opérations](https://www.cnil.fr/fr/securite-tracer-les-operations)
- Auteur ou organisme : CNIL.
- Date de publication : 14 mars 2024.
- Pourquoi elle est fiable : guide officiel qui précise les précautions à appliquer aux journaux.
- Confirmée par quelle autre source : la recommandation détaillée de la CNIL (source 1).

**Source 3**

- Titre et lien : [Régions cloud prises en charge](https://docs.snowflake.com/en/user-guide/intro-regions)
- Auteur ou organisme : Snowflake.
- Date de publication ou de mise à jour : non indiquée. Page consultée le 17 décembre 2026.
- Pourquoi elle est fiable : documentation officielle du fournisseur qui associe les codes de région à leur emplacement.
- Confirmée par quelle autre source : la documentation Snowflake sur les [identifiants de compte](https://docs.snowflake.com/en/user-guide/admin-account-identifier) associe aussi `eu-central-2` à Zurich.

**Source 4**

- Titre et lien : [Décisions d’adéquation pour les pays hors UE](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en)
- Auteur ou organisme : Commission européenne.
- Date de référence : 15 janvier 2024 pour le rapport de réexamen cité sur la page.
- Pourquoi elle est fiable : la Commission européenne publie les décisions d’adéquation et en assure le suivi.
- Confirmée par quelle autre source : le rapport de réexamen du 15 janvier 2024, accessible depuis cette page, confirme le maintien de l’adéquation pour la Suisse.

**Source 5**

- Titre et lien : [La loi Informatique et Libertés — Article 45](https://www.cnil.fr/fr/le-cadre-national/la-loi-informatique-et-libertes)
- Auteur ou organisme : République française.
- Date : article en vigueur depuis le 1er juin 2019.
- Pourquoi elle est fiable : texte législatif qui fixe l'âge du consentement numérique en France.
- Confirmée par quelle autre source : la recommandation de la CNIL (source 6).

**Source 6**

- Titre et lien : [Rechercher le consentement d'un parent pour les mineurs de moins de 15 ans](https://www.cnil.fr/fr/recommandation-4-rechercher-le-consentement-dun-parent-pour-les-mineurs-de-moins-de-15-ans)
- Auteur ou organisme : CNIL.
- Date de publication : 9 juin 2021.
- Pourquoi elle est fiable : recommandation officielle de l'autorité française de protection des données.
- Confirmée par quelle autre source : l'article 45 de la loi Informatique et Libertés (source 5).

**Source 7**

- Titre et lien : [Licence Ouverte 2.0](https://www.data.gouv.fr/pages/legal/licences/etalab-2-0)
- Auteur ou organisme : Etalab.
- Date : avril 2017.
- Pourquoi elle est fiable : texte officiel définissant les conditions de réutilisation des données publiques sous cette licence.
- Confirmée par quelle autre source : le [guide juridique de data.gouv.fr](https://guides.data.gouv.fr/guides/guide-juridique/reutilisateurs-de-donnees/respecter-les-conditions-de-reutilisation).

**Source 8**

- Titre et lien : [Parcoursup 2025](https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-parcoursup/)
- Auteur ou organisme : ministère de l'Enseignement supérieur.
- Date de dernière mise à jour : 9 mars 2026.
- Pourquoi elle est fiable : portail officiel du producteur des données.
- Confirmée par quelle autre source : le texte officiel de la Licence Ouverte 2.0 (source 7), qui précise les conditions de réutilisation.

**Source 9**

- Titre et lien : [Référentiel relatif aux traitements de données personnelles mis en œuvre aux fins de gestion des activités commerciales (PDF)](https://www.cnil.fr/sites/cnil/files/atoms/files/referentiel_traitements-donnees-caractere-personnel_gestion-activites-commerciales.pdf)
- Auteur ou organisme : CNIL (délibération n° 2021-131).
- Date de publication : 23 septembre 2021.
- Pourquoi elle est fiable : référentiel officiel de l'autorité française de protection des données encadrant la gestion des clients, des prospects et de la prospection commerciale.
- Confirmée par quelle autre source : le [guide pratique sur les durées de conservation](https://www.cnil.fr/sites/cnil/files/atoms/files/guide_durees_de_conservation.pdf) (source 10) et la fiche [Les durées de conservation des données](https://www.cnil.fr/fr/les-durees-de-conservation-des-donnees).

**Source 10**

- Titre et lien : [Guide pratique : Les durées de conservation (PDF)](https://www.cnil.fr/sites/cnil/files/atoms/files/guide_durees_de_conservation.pdf)
- Auteur ou organisme : CNIL (en collaboration avec le Service interministériel des archives de France — SIAF).
- Date de publication : juillet 2020.
- Pourquoi elle est fiable : guide officiel précisant la distinction entre base active, archivage intermédiaire et anonymisation irréversible en application de l'article 5.1.e du RGPD.
- Confirmée par quelle autre source : le référentiel gestion des activités commerciales de la CNIL (source 9).

---

## 2. Ce que disent les sources

### Durée de conservation des clients et prospects

- Ce que recommande la source : en base active, la CNIL recommande une durée maximale de 3 ans pour les données des prospects non clients, et de 3 ans après la fin de la relation commerciale pour les données clients utilisées à des fins de prospection. Au-delà, les données doivent être supprimées ou anonymisées de manière irréversible, sauf obligation légale ou besoin probatoire justifiant un archivage intermédiaire à accès restreint (ex. 10 ans pour les pièces comptables et factures).
- Point de départ de la durée :
  - Pour un prospect : date de collecte des données ou date du dernier contact émanant du prospect (demande de documentation, clic sur un lien hypertexte dans un e-mail, etc. ; une relance envoyée par la PME sans réponse ne réinitialise pas le délai).
  - Pour un client : fin de la relation commerciale (dernier achat, expiration d'une garantie, fin d'un contrat ou dernier contact émanant du client).
- La règle de la PME est-elle conforme : oui pour la durée en base active. La règle des 3 ans à compter du dernier contact émanant de la personne (date_dernier_contact), suivie d'une agrégation statistique anonyme et de la suppression des fiches identifiantes (procédure P4 : 357 fiches inactives anonymisées sur 1 200 après dédoublonnage P1), est conforme au référentiel de la CNIL. Deux points de vigilance restent à prévoir pour la PME :
  1. Séparer le CRM commercial d'un éventuel archivage intermédiaire pour les obligations légales (facturation / comptabilité sur 10 ans).
  2. Tenir une liste d'opposition (« liste repoussoir ») conservée au minimum 3 ans lorsqu'une personne s'oppose à la prospection, afin d'éviter toute nouvelle sollicitation.
- Sources : 9 et 10.

### Durée de conservation des journaux de connexion

- Ce que recommande la source : la CNIL recommande, en règle générale,
  une conservation de six mois à un an à compter de chaque événement.
- La règle de la PME est-elle conforme : la durée d’un an prévue par
  le brief est dans la fourchette recommandée. La PME doit justifier
  ce choix au regard de ses besoins de sécurité. P5 prévoit de supprimer
  les événements qui dépassent cette durée.

### Hébergement de notre application et de notre base

- Hébergeur de l’application : la maquette Streamlit a été testée
  en local. L’hébergeur d’un éventuel déploiement reste à confirmer.
- Pays ou région d’hébergement : le compte Snowflake utilise
  AWS Zurich, en Suisse. Nous avons relevé le code `eu-central-2.aws`
  dans l’URL de Snowsight et vérifié sa correspondance dans la
  documentation officielle de Snowflake.
- Transfert hors UE : la région Snowflake identifiée est en Suisse,
  hors de l’Union européenne. Les autres flux éventuels, notamment
  les sauvegardes et les accès de support, restent à vérifier.
- Ce que cela implique : la Suisse bénéficie d’une décision
  d’adéquation de la Commission européenne. La PME doit documenter
  les flux et vérifier les conditions contractuelles de ses prestataires.

### Consentement des mineurs

- Âge retenu en France et texte qui le fixe : 15 ans,
  conformément à l'article 45 de la loi Informatique et
  Libertés et à l'article 8 du RGPD. Pour les services en
  ligne concernés, avant 15 ans, le consentement conjoint
  du mineur et du titulaire de l'autorité parentale est
  nécessaire.

- Conséquence pour la newsletter : en l'absence de preuve
  du consentement parental, la règle de la PME exclut les
  moins de 15 ans de la newsletter. Un consentement vide
  est également considéré comme une absence de consentement.

- Application dans notre projet : la procédure P2 corrige
  les consentements invalides et remplace les dates de
  naissance par des tranches d'âge.

- Résultat des tests locaux : 141 consentements ont été
  corrigés, dont 136 consentements vides et 5 consentements
  de mineurs de moins de 15 ans.

- Sources : 5 et 6.

### Hébergement de notre application et de notre base

- Hébergeur de l'application : …
- Pays ou région d'hébergement (comment l'avez-vous vérifié) : …
- Transfert hors UE : oui / non : …
- Ce que cela implique : …

### Licence de nos jeux de données ouverts

- Jeux de données utilisés :
  - [Parcoursup 2024](https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-parcoursup_2024/)
  - [Parcoursup 2025](https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-parcoursup/)
  - [Baccalauréat par académie](https://www.data.gouv.fr/datasets/le-baccalaureat-par-academie)

- Licence : Licence Ouverte 2.0 (Etalab).

- Notre usage est-il autorisé : oui, cette licence autorise
  la réutilisation, la modification, l'analyse et la
  redistribution des données, à des fins commerciales
  ou non commerciales.

- Conditions à respecter : mentionner le producteur,
  la source et la date de dernière mise à jour des données
  utilisées. Ne pas induire les utilisateurs en erreur.

- Application dans notre projet : indiquer les sources
  et les licences dans la documentation GitHub et dans
  la page méthodologie de notre application Streamlit.

- Limite : cette licence ne couvre pas les données
  personnelles du CRM ni les journaux de connexion,
  qui restent soumis au RGPD.

- Sources : 7 et 8, ainsi que les fiches des jeux de
  données indiquées ci-dessus.

---

1. **Limiter les données enregistrées à la connexion.** Consigner
   l’horodatage et le résultat de la tentative. En cas d’échec,
   éviter d’enregistrer la saisie brute, qui peut contenir un mot de passe.

2. **Automatiser la purge des journaux.** Planifier P5 chaque jour
   pour supprimer les événements de plus d’un an, conformément à
   la durée prévue par le brief. Prévoir une alerte en cas d’échec
   et désigner la personne chargée de la traiter.

3. **Vérifier l’hébergement avant le déploiement.** Identifier
   l’hébergeur et la région de l’application Streamlit. Vérifier
   également où sont conservées les sauvegardes et depuis quels pays
   le support peut accéder aux données.

---

- Outil d’agrégation choisi : une alerte par e-mail avec des
  mots-clés ciblés sur la journalisation, l’hébergement et les
  transferts de données.
- Pourquoi cet outil est adapté aux sources visées : il permet
  de repérer des publications sur les sites de la CNIL, de la
  Commission européenne et de Snowflake. Chaque information
  retenue est vérifiée sur le site officiel.
- Rythme de veille proposé, et qui s’en charge : revue mensuelle
  par un membre de l’équipe, à tour de rôle. Le premier référent
  est à désigner avec le groupe.
- Format de partage des synthèses à l’équipe : une courte note
  dans le dépôt GitHub avec la date, le lien officiel, ce qui
  change pour le projet et l’action à envisager.
