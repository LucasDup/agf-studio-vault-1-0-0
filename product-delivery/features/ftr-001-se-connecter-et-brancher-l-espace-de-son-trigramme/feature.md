---
id: ftr-001
type: feature
title: Se connecter et brancher l'espace de son trigramme
status: draft
template_version: 8
slice: null
budget_days: null
opportunity: null
outcomes: []
depends_on: []
---

# ftr-001 · Se connecter et brancher l'espace de son trigramme

## Pourquoi

C'est le socle de la tranche partagée (`prd#d41`) : sur le serveur, personne n'entre dans un espace sans la connexion GitHub par le SSO de l'entreprise et l'habilitation par l'annuaire (`prd#d28`, `prd#d30`) `[déclaré]`.
Sur le poste, la connexion par un jeton collé et les jetons GitLab suffisent (`ftr-007`, `adr-025`) ; le SSO est la partie difficile, que le spike `spk-002` éprouve pour savoir s'il faut demander une ouverture à l'équipe de l'entreprise (`prd#d41`).
Les product owners et les business analysts habilités d'un trigramme sont concernés.

## Résultat attendu

Sur le serveur, un membre habilité du trigramme d'agf-studio entre dans son espace avec son compte GitHub d'entreprise, et choisit les repositories liés ; une personne sans habilitation n'y entre pas.

## Solution

**Dans le périmètre**

- La connexion par le compte GitHub d'entreprise, par le SSO, avec le contrôle d'appartenance à l'organisation (`req-041`, `adr-003`), et le spike `spk-002`.
- L'accès aux espaces selon l'habilitation agf-studio du trigramme, lue dans l'annuaire (`prd#d28`, `req-042`).
- Le choix des repositories liés à l'espace, par l'utilisateur de l'espace (`req-044`, `prd#d51`).

**Exclu**

- La connexion par un jeton GitHub collé, la saisie des jetons GitLab et le suivi de leur expiration : ils sont dans `ftr-007`, de la tranche locale (`prd#d41`, `ftr-001#d3`).
- L'affichage des repositories liés avec leur rôle : il est dans `ftr-005`, de la tranche locale (`ftr-001#d4`).
- Plus de deux rôles dans un espace : deux rôles, utilisateur et viewer, seul l'utilisateur lie (`prd#d51`).
- Plusieurs trigrammes sur le serveur (`adr-022`).
- Le setup guidé et la progression (`ftr-004`).

**Contraintes et pièges**

- La connexion GitHub doit respecter la règle OIDC de l'entreprise ou faire l'objet d'une dérogation (`architecture#q31`, `spk-002`).
- Sur le serveur, la feature suit le profil partagé d'`adr-025` (`adr-003`).

## Évolutions d'interface

À définir par l'architecte avant la validation de cette feature : les contrats de la connexion par le SSO et du choix des repositories liés sur le serveur ne sont pas encore listés (`architecture#q33`).

## Terminé quand

1. Un membre de l'organisation GitHub de l'entreprise se connecte par le SSO sous son identité, et un compte hors de l'organisation est refusé sans voir aucun espace (`req-041#ac1`, `req-041#ac2`).
2. Un membre habilité pour le trigramme d'agf-studio entre dans son espace, et une personne sans habilitation n'en voit aucun (`req-042#ac1`, `req-042#ac3`).
3. Un espace non habilité ne s'ouvre pas par son adresse, et une habilitation retirée prend effet à la requête suivante (`req-042#ac2`, `req-042#ac5`).
4. L'utilisateur de l'espace choisit les repositories liés parmi ceux que le vault déclare, chacun avec son rôle, et seuls ceux qu'il a choisis sont liés (`req-044#ac1`, `req-044#ac2`).
5. Le spike `spk-002` dit, pour le SSO, l'autorisation de l'application par l'organisation et la lecture de l'appartenance, si chacune passe sans l'équipe de l'entreprise ou quelle demande lui faire.

## Décisions

- **d3** · 2026-10-22 · La feature ne garde que la tranche partagée : la connexion GitHub par le SSO (req-041, adr-003) et son spike spk-002, l'habilitation par l'annuaire (prd#d28, req-042) et le choix des repositories liés, par tout membre de l'espace (req-044, prd#d29) ; la connexion par jeton collé, la saisie des jetons GitLab et leur expiration passent dans ftr-007 ; elle suit le profil partagé d'adr-025.
  - Raison : prd#d41, décision du product owner d'agf-studio [déclaré] (2026-10-22), remplace prd#d32 : la connexion par jeton et les jetons GitLab entrent dans la tranche locale ; la règle est portée par adr-025. Réponse du product owner du 2026-10-22 : tout membre choisit les repositories liés. req-043 et req-045 ne doivent plus nommer ftr-001 dans leurs features (agf-capability).
  - Alternatives écartées : Garder les jetons GitLab dans ftr-001 : écarté, prd#d41 les met sur le poste.
  - Remplace : ftr-001#d1
  - Décidé par : product owner d'agf-studio
_2 décisions remplacées, voir l'historique._

- **d4** · 2026-10-22 · L'affichage des repositories liés avec leur rôle (req-027) est dans ftr-005, de la tranche locale ; le choix des repositories liés (req-044) reste dans ftr-001, et tout membre de l'espace le fait. [déclaré] (product owner d'agf-studio, 2026-10-21 et 2026-10-22)
  - Raison : Reprend ftr-001#d2 sans ses deux points périmés : le choix n'est plus réservé au tech lead (réponse du product owner du 2026-10-22, prd#d29), et la tranche se lit dans prd#d41, qui remplace prd#d32. req-044 dit encore « le tech lead » : agf-capability le corrige.
  - Remplace : ftr-001#d2
  - Décidé par : PM (agf-feature, séance du product owner d'agf-studio)
