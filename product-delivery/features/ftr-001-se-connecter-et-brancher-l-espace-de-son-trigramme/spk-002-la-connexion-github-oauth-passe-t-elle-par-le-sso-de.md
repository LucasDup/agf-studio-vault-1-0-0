---
id: spk-002
type: spike
title: "La connexion GitHub OAuth passe-t-elle par le SSO de l'entreprise depuis le poste, ou faut-il demander une ouverture ?"
status: draft
template_version: 3
requirements: [req-041]
depends_on: []
role: null
---

# spk-002 · La connexion GitHub OAuth passe-t-elle par le SSO de l'entreprise depuis le poste, ou faut-il demander une ouverture ?

## Description

Une application GitHub OAuth d'agf-studio peut-elle connecter un compte géré de l'entreprise, en passant par son SSO, et lire son appartenance à l'organisation, sans action de l'équipe qui administre l'organisation GitHub ?
On ne sait pas si l'organisation laisse une application OAuth tierce accéder à ses données (restriction d'accès des applications OAuth), ni si le SSO de l'entreprise accepte le flux ; `adr-003` le suppose et `architecture#q31` demande s'il respecte la règle OIDC de l'entreprise.
La connexion de la tranche partagée (`ftr-001`, `req-041`) attend la réponse ; la tranche locale s'en passe par `adr-005`. La réponse dit au product owner s'il doit demander une ouverture à l'équipe de l'entreprise, et nourrit une décision de `ftr-001` et, si besoin, une exception d'architecture.

## Approche

Durée maximale : 1 jour `[hypothèse]`. À la fin, la meilleure réponse disponible est consignée, pas une réponse parfaite.

1. Recherche : lire les réglages de l'organisation GitHub visibles par un membre (applications OAuth autorisées, SSO exigé) et la règle `ck:7-securite#7-6-oidc-oauth2@6630f5f`.
2. Prototype : enregistrer une application GitHub OAuth de test sous le compte du product owner, lancer depuis le poste le flux Authorization Code avec PKCE, se connecter avec un compte géré, puis lire l'identité et l'appartenance à l'organisation avec le jeton obtenu.
3. Mesure : noter à quelle étape le flux passe ou s'arrête (écran du SSO, demande d'autorisation de l'application, refus de l'organisation, appartenance illisible), avec le message affiché.
4. Jeton collé du poste (`adr-005`) : créer un jeton fine-grained du compte avec « Copilot Requests », noter si l'entreprise interdit ces jetons ou exige le SSO pour Copilot, vérifier que Copilot CLI l'accepte, et relever ce que `GET /user` et `GET /user/memberships/orgs/{org}` répondent avec lui ; dire si un contrôle d'appartenance est possible sans second jeton.
5. Validation : le product owner et l'Architect acceptent la réponse ; le résultat est consigné en décision de `ftr-001`, et l'hypothèse de jeton d'`adr-005` est confirmée ou remplacée.

Réponse suffisante : on peut dire, pour chacune des trois étapes (SSO, autorisation de l'application par l'organisation, lecture de l'appartenance), si elle passe sans l'équipe de l'entreprise ou quelle demande lui faire.

## Critères d'acceptation

1. **Le flux OAuth avec PKCE a été essayé depuis le poste avec un compte géré, et chaque étape est notée passée ou arrêtée, avec le message**
   Vérification : rapport du prototype joint au spike, dans `inbox/spike-spk-002/`.
2. **La demande à faire à l'équipe de l'entreprise est écrite, ou il est établi qu'aucune n'est nécessaire**
   Vérification : section « Demande » du rapport.
3. **La conformité à la règle OIDC de l'entreprise est tranchée ou son écart est nommé**
   Vérification : réponse à `architecture#q31`, ou décision d'exception de l'architecture.
4. **La réponse est consignée en décision de `ftr-001` et le product owner et l'Architect l'ont acceptée**
   Vérification : décision de `ftr-001` qui cite ce spike.

## Références

- ftr-001 : la feature qui contient le spike
- req-041 : la connexion par le compte GitHub d'entreprise
- adr-003 : la connexion par GitHub OAuth et le SSO
- adr-005 : l'exception de la tranche locale, jeton collé
- architecture#q31 : la conformité à la règle OIDC de l'entreprise
