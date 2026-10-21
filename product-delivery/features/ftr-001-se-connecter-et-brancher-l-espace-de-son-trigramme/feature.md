---
id: ftr-001
type: feature
title: Se connecter et brancher l'espace de son trigramme
status: draft
template_version: 4
kpis: []
depends_on: []
---

# ftr-001 · Se connecter et brancher l'espace de son trigramme

## Pourquoi

C'est le socle de la tranche partagée (`prd#d32`) : sur le serveur, aucun agent ne tourne sans connexion ni espace branché, et le premier espace est celui d'agf-studio (`prd#d16`, `prd#d30`) `[déclaré]`. La tranche locale n'en a pas besoin : l'espace y est déclaré dans la configuration du poste (`ftr-002`, `ftr-003`).
Le tech lead du trigramme et les product owners et business analysts habilités sont concernés ; aujourd'hui, chacun configure la méthode sur son poste dans VS Code `[déclaré]` (`prd#d12`).

## Résultat attendu

Le tech lead ouvre l'espace d'agf-studio et le relie à son vault et aux seuls repositories choisis, sans rien configurer sur un poste, et seuls les membres habilités y entrent.

## Périmètre

**Dans le périmètre**

- La connexion par le compte GitHub d'entreprise, par le SSO, avec le contrôle d'appartenance à l'organisation (`cap-acces`).
- L'accès aux espaces selon l'habilitation agf-studio du trigramme (`prd#d28`).
- L'administration de l'espace : saisie des deux jetons GitLab, contrôle de la lecture seule du jeton du code, expiration, et choix des repositories liés par le tech lead (`cap-administration`, `jrn-011`).

**Hors périmètre**

- L'affichage des repositories liés avec leur rôle : il est dans `ftr-005`, de la tranche locale (`ftr-001#d2`).
- Plusieurs niveaux d'accès dans un espace : un seul droit au MVP (`prd#d29`).
- Plusieurs trigrammes sur le serveur (`adr-047`).
- Le setup guidé et la progression (`ftr-004`).
- La tranche locale : aucune connexion, aucun jeton (`prd#d32`).

**Contraintes**

- Aucun jeton n'est réaffiché, renvoyé par l'API ni journalisé (`req-032`), et les jetons sont chiffrés en base (`req-033`).
- La connexion GitHub doit respecter la règle OIDC de l'entreprise ou faire l'objet d'une dérogation (`architecture#q31`).

## Évolutions de contrat

À définir par l'architecte avant la validation de cette feature : les contrats de la plateforme (connexion, espaces, jetons, repositories liés) ne sont pas encore listés (`architecture#q33`) ; cette feature est de la tranche partagée et vient après `ftr-002` et `ftr-003`.

## Terminé quand

1. Un compte GitHub hors de l'organisation de l'entreprise est refusé sans voir aucun espace (`req-041#ac2`).
2. Un membre habilité pour le trigramme d'agf-studio entre dans son espace, et une personne sans habilitation lit qu'il faut la demander (`req-042#ac1`, `req-042#ac3`).
3. Un jeton du code qui donne un droit d'écriture est refusé sans rien enregistrer (`req-043#ac2`).
4. L'espace ne lie que les repositories choisis par le tech lead, chacun avec son rôle (`req-044#ac1`, `req-044#ac2`).
5. La date d'expiration de chaque jeton est visible des membres de l'espace (`req-045#ac1`).

## Décisions

- **d1** · 2026-10-20 · La feature est de la tranche partagée et vient après ftr-002 et ftr-003 ; la tranche locale n'a ni connexion ni jeton.
  - Raison : prd#d32, décision du product owner d'agf-studio [déclaré] (2026-10-20) ; adr-053.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-10-21 · L'affichage des repositories liés avec leur rôle (req-027) quitte ftr-001 pour ftr-005, de la tranche locale ; le choix des repositories par le tech lead (req-044) reste dans ftr-001. La ligne « Dans le périmètre » de l'administration de l'espace ne garde que le choix. [déclaré] (product owner d'agf-studio, 2026-10-21)
  - Raison : Le product owner juge l'affichage des repositories liés « clé » et le veut dans la tranche locale maintenant ; il n'a besoin ni de connexion ni de jeton, alors que le choix par le tech lead dépend des jetons GitLab, de la tranche partagée (prd#d32). req-027 ne nomme plus que ftr-005.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
