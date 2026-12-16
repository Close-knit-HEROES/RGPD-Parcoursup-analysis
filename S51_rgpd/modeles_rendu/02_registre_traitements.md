# 02 · Inventaire des données personnelles et registre des traitements

**Groupe :**
**Membres :**
**À remplir : mardi 15 (étapes 7 à 10)**

> Remplissez dans l'ordre. Remplacez chaque `…` par votre réponse.

---

<a id="inventaire"></a>

## 1. Inventaire colonne par colonne (étape 7)

> Catégories possibles : directement identifiante / indirectement identifiante / sensible / hautement personnelle / non personnelle.
> « Nécessaire » : la PME en a-t-elle besoin pour l'usage prévu ? Si non, que proposez-vous (supprimer, réduire, remplacer) ?

### Table clients

- **id_client** · catégorie : indirectement identifiante · nécessaire : oui · proposition : conserver comme identifiant unique.
- **civilite** · catégorie : indirectement identifiante · nécessaire : non · proposition : supprimer.
- **nom** · catégorie : directement identifiante · nécessaire : oui · proposition : conserver.
- **prenom** · catégorie : directement identifiante · nécessaire : oui · proposition : conserver.
- **email** · catégorie : directement identifiante · nécessaire : oui · proposition : conserver pour les communications nécessaires.
- **telephone** · catégorie : directement identifiante · nécessaire : selon le besoin · proposition : rendre facultatif.
- **date_naissance** · catégorie : indirectement identifiante · nécessaire : non sous sa forme exacte · proposition : remplacer par une tranche d'âge conformément aux règles de la PME.
- **adresse** · catégorie : indirectement identifiante · nécessaire : uniquement en cas de livraison ou de facturation · proposition : limiter à ces usages.
- **code_postal** · catégorie : indirectement identifiante · nécessaire : selon le besoin · proposition : conserver si utile à l'analyse géographique.
- **ville** · catégorie : indirectement identifiante · nécessaire : selon le besoin · proposition : conserver si utile à l'analyse géographique.
- **date_creation** · catégorie : indirectement identifiante · nécessaire : oui · proposition : conserver pour le suivi du client.
- **date_dernier_achat** · catégorie : indirectement identifiante · nécessaire : oui · proposition : conserver pour le suivi commercial.
- **date_dernier_contact** · catégorie : indirectement identifiante · nécessaire : oui · proposition : conserver pour le suivi de la relation client.
- **nb_achats** · catégorie : indirectement identifiante · nécessaire : oui · proposition : conserver pour l'analyse commerciale.
- **montant_total_eur** · catégorie : indirectement identifiante · nécessaire : oui · proposition : conserver avec un accès limité.
- **consentement_newsletter** · catégorie : indirectement identifiante · nécessaire : oui · proposition : conserver pour respecter le choix du client. Les 136 consentements non renseignés doivent être considérés comme un refus. Parmi les 12 personnes âgées de moins de 15 ans, 5 ont un consentement égal à « oui ». Ces consentements doivent être invalidés conformément aux règles de la PME.
- **canal_acquisition** · catégorie : indirectement identifiante · nécessaire : oui pour l'analyse marketing · proposition : privilégier les statistiques agrégées.
- **commentaire_conseiller** · catégorie(s) réellement présente(s) : directement identifiante (email, téléphone, coordonnées de tiers), indirectement identifiante (habitudes d'achat), sensible (santé, religion, appartenance syndicale et opinions politiques), hautement personnelle (IBAN) · nécessaire : oui, uniquement pour le suivi de la relation client · proposition : masquer les coordonnées en double et les données bancaires, supprimer les commentaires contenant des données sensibles ou des jugements sur les clients. L'exploration a identifié 12 commentaires contenant un IBAN, 64 contenant le caractère @ et 32 contenant le mot « Joignable ». Un risque de transmission de documents à des tiers sans autorisation vérifiée a également été identifié. Conserver uniquement les informations utiles, objectives et pertinentes pour la relation client.

### Table utilisateurs

- **username** · catégorie : directement identifiante (prénom.nom ou email) · nécessaire : oui · proposition : conserver pour l'authentification.
- **password_hash** · catégorie : hautement personnelle (donnée d'authentification confidentielle) · nécessaire : oui · proposition : conserver uniquement sous forme de hash sécurisé Argon2id, jamais en clair.
- **display_name** · catégorie : directement identifiante si le nom réel est utilisé · nécessaire : non pour l'authentification · proposition : limiter à un prénom ou un pseudonyme pour l'affichage.
- **role** · catégorie : indirectement identifiante · nécessaire : oui pour la gestion des droits · proposition : conserver et limiter les droits selon les besoins de chaque utilisateur.

Les comptes utilisateurs sont configurés dans les secrets Streamlit ou les variables d'environnement, et non dans une table SQL dans le code actuel. La liste des utilisateurs autorisés (allowed_users) permet de restreindre les accès à l'application.

### Table journal_connexions

- **id_evenement** · catégorie : indirectement identifiante · nécessaire : oui · proposition : conserver comme identifiant unique de chaque événement.
- **horodatage** · catégorie : indirectement identifiante · nécessaire : oui · proposition : conserver pour le suivi des connexions et l'application de la durée de conservation.
- **identifiant_saisi** · catégorie(s) réellement présente(s) : directement identifiante (emails nominatifs), indirectement identifiante (identifiants génériques associés aux données du journal), hautement personnelle (saisies ressemblant à des mots de passe) · nécessaire : oui pour la traçabilité des connexions · proposition : vérifier les identifiants avec les comptes autorisés, masquer les saisies suspectes et empêcher l'enregistrement des mots de passe.
- **adresse_ip** · catégorie : indirectement identifiante · nécessaire : oui pour la sécurité · proposition : limiter les accès et pseudonymiser lorsque l'adresse complète n'est plus nécessaire.
- **resultat** · catégorie : indirectement identifiante · nécessaire : oui · proposition : conserver pour identifier les succès et les échecs de connexion.
- **navigateur** · catégorie : indirectement identifiante · nécessaire : selon le besoin de sécurité · proposition : limiter aux informations techniques utiles.

Les trois colonnes les plus risquées, et pourquoi :

1. **commentaire_conseiller** : présence de données sensibles, bancaires et de jugements inappropriés. Risques de discrimination, de fraude et d'atteinte à la vie privée.
2. **identifiant_saisi** : présence d'emails nominatifs et de 12 saisies ressemblant à des mots de passe. Risques d'usurpation d'identité et d'accès frauduleux.
3. **password_hash** : présence des empreintes cryptographiques des mots de passe. Risque de compromission des comptes en cas de divulgation.

---

<a id="liste"></a>

## 2. Liste des traitements (étape 8)

> Un traitement = un usage avec un but. Pensez à la base **et** à l'application.

- T1 : Gestion de la relation client et du suivi des prospects (CRM).
- T2 : Gestion des consentements et envoi de la newsletter.
- T3 : Analyse commerciale et production de statistiques sur les clients et les achats.
- T4 : Gestion des comptes utilisateurs, authentification et contrôle des accès à l'application.
- T5 : Journalisation des connexions, surveillance de la sécurité et détection des anomalies.

---

<a id="fiches"></a>

## 3. Fiches du registre (étape 9)

> Une fiche par traitement. Chaque membre rédige au moins une fiche seul et la signe.

### Fiche T1 · …

**Rédigée par :** …

- Responsable du traitement et contact : …
- Finalité (en une phrase) : …
- Base légale, et pourquoi celle-ci : …
- Personnes concernées : …
- Catégories de données (signalez les données sensibles) : …
- Destinataires (qui y accède) : …
- Hébergement et transferts hors UE (vérifié comment ?) : …
- Durée de conservation et point de départ : …
- Ce qui se passe à la fin de la durée : …
- Mesures de sécurité : …

### Fiche T2 · Gestion des consentements et envoie de la newsletter

**Rédigée par :** DIABY Diakemba

- Responsable du traitement et contact : …
- Finalité (en une phrase) : …
- Base légale, et pourquoi celle-ci : …
- Personnes concernées : …
- Catégories de données (signalez les données sensibles) : …
- Destinataires (qui y accède) : …
- Hébergement et transferts hors UE (vérifié comment ?) : …
- Durée de conservation et point de départ : …
- Ce qui se passe à la fin de la durée : …
- Mesures de sécurité : …

### Fiche T3 · …

**Rédigée par :** …

- Responsable du traitement et contact : …
- Finalité (en une phrase) : …
- Base légale, et pourquoi celle-ci : …
- Personnes concernées : …
- Catégories de données (signalez les données sensibles) : …
- Destinataires (qui y accède) : …
- Hébergement et transferts hors UE (vérifié comment ?) : …
- Durée de conservation et point de départ : …
- Ce qui se passe à la fin de la durée : …
- Mesures de sécurité : …

### Fiche T4 · Authentification et gestion des comptes utilisateurs

**Rédigée par :** Émilie Farah

- Responsable du traitement et contact : La PME, représentée par sa direction, car elle décide des finalités et des moyens du traitement. Les coordonnées du DPO ne sont pas communiquées dans le brief.

- Finalité (en une phrase) : Sécuriser l'accès à l'application grâce à des identifiants individuels afin d'empêcher les accès non autorisés et de protéger les données.

- Base légale, et pourquoi celle-ci : Intérêt légitime (article 6.1.f du RGPD), car la PME a besoin de protéger son application et ses données, dans le respect des droits des utilisateurs.

- Personnes concernées : Les utilisateurs disposant d'un compte et d'une autorisation d'accès à l'application.

- Catégories de données (signalez les données sensibles) : Identifiant de connexion, nom d'affichage, rôle et empreinte cryptographique du mot de passe. Données directement et indirectement identifiantes, ainsi que données d'authentification confidentielles. Aucune donnée sensible au sens de l'article 9 identifiée.

- Destinataires (qui y accède) : Les administrateurs et les personnes habilitées par la PME à gérer les comptes utilisateurs.

- Hébergement et transferts hors UE (vérifié comment ?) : Application développée avec Streamlit. Hébergement sur Snowflake envisagé, mais restant à confirmer. La localisation des serveurs et les éventuels transferts hors UE doivent être vérifiés.

- Durée de conservation et point de départ : À compter de la création du compte et pendant la durée de l'habilitation de l'utilisateur. Cette règle reste à valider par la PME.

- Ce qui se passe à la fin de la durée : Révocation des autorisations d'accès et suppression du compte devenu inutile.

- Mesures de sécurité : Hachage des mots de passe avec Argon2id, contrôle des identifiants, liste des utilisateurs autorisés et gestion des sessions. Les anciens hash SHA-256 devront être migrés vers Argon2id.
  

### Fiche T5 · Journalisation des connexions et sécurité de l'application

**Rédigée par :** Émilie Farah

- Responsable du traitement et contact : La PME, représentée par sa direction. Les coordonnées du DPO ne sont pas communiquées dans le brief.

- Finalité (en une phrase) : Conserver une trace des tentatives de connexion réussies ou échouées afin de détecter les anomalies et de prévenir les accès non autorisés à l'application.

- Base légale, et pourquoi celle-ci : Intérêt légitime (article 6.1.f du RGPD), car la PME doit assurer la sécurité de son application et pouvoir identifier les éventuels incidents, dans le respect des droits des personnes.

- Personnes concernées : Les utilisateurs de l'application ainsi que les personnes tentant de s'y connecter, même lorsque leur identifiant est inconnu.

- Catégories de données (signalez les données sensibles) : Identifiant de l'événement, horodatage, identifiant saisi, adresse IP, résultat de la connexion et navigateur. Présence de données directement et indirectement identifiantes, ainsi que de 12 saisies ressemblant à des mots de passe nécessitant une protection renforcée. Aucune donnée sensible au sens de l'article 9 identifiée dans notre exploration.

- Destinataires (qui y accède) : Les administrateurs et les personnes habilitées par la PME à assurer la sécurité de l'application.

- Hébergement et transferts hors UE (vérifié comment ?) : Application développée avec Streamlit. Hébergement sur Snowflake envisagé, mais restant à confirmer. La localisation du stockage du journal et les éventuels transferts hors UE doivent être vérifiés.

- Durée de conservation et point de départ : Un an à compter de la date de chaque tentative de connexion, conformément aux règles fixées par la PME.

- Ce qui se passe à la fin de la durée : Suppression des événements dépassant la durée de conservation. Au 14/12/2026, 1 950 événements doivent être supprimés sur les 3 272 événements initiaux.

- Mesures de sécurité : Limiter les accès au journal, masquer les saisies ressemblant à des mots de passe, empêcher l'enregistrement de secrets lors des futures connexions et mettre en place une purge périodique. Après suppression des événements anciens, trois saisies suspectes restent à masquer. Ces opérations seront mises en œuvre dans la procédure P5.
---

## 4. Relecture croisée interne (étape 10)

- … a relu la fiche … · question posée : …
- … a relu la fiche … · question posée : …
- … a relu la fiche … · question posée : …
