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
---

## 2. Ce que disent les sources

### Durée de conservation des clients et prospects
- Ce que recommande la source : …
- Point de départ de la durée : …
- La règle de la PME est-elle conforme : …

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
- Âge retenu en France et texte qui le fixe : …
- Conséquence pour la newsletter : …

### Hébergement de notre application et de notre base
- Hébergeur de l'application : …
- Pays ou région d'hébergement (comment l'avez-vous vérifié) : …
- Transfert hors UE : oui / non : …
- Ce que cela implique : …

### Licence de notre jeu de données ouvert
- Licence : …
- Notre usage est-il autorisé, et à quelles conditions : …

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
