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

Sans connexion ni espace, aucun agent ne tourne : c'est le socle du MVP sur serveur, où le premier espace est celui d'agf-studio (`prd#d16`, `prd#d24` remplacée par `prd#d30`) `[déclaré]`.
Le tech lead du trigramme et les product owners et business analysts habilités sont concernés ; aujourd'hui, chacun configure la méthode sur son poste dans VS Code `[déclaré]` (`prd#d12`).

## Résultat attendu

Le tech lead ouvre l'espace d'agf-studio et le relie à son vault et aux seuls repositories choisis, sans rien configurer sur un poste, et seuls les membres habilités y entrent.

## Périmètre

**Dans le périmètre**

- La connexion par le compte GitHub d'entreprise, par le SSO, avec le contrôle d'appartenance à l'organisation (`cap-acces`).
- L'accès aux espaces selon l'habilitation agf-studio du trigramme (`prd#d28`).
- L'administration de l'espace : saisie des deux jetons GitLab, contrôle de la lecture seule du jeton du code, expiration, choix des repositories liés et leur affichage avec leur rôle (`cap-administration`, `jrn-011`).

**Hors périmètre**

- Plusieurs niveaux d'accès dans un espace : un seul droit au MVP (`prd#d29`).
- Plusieurs trigrammes sur le serveur (`adr-047`).
- Le setup guidé et la progression (feature de la mise en route guidée).

**Contraintes**

- Aucun jeton n'est réaffiché, renvoyé par l'API ni journalisé (`req-032`), et les jetons sont chiffrés en base (`req-033`).
- La connexion GitHub doit respecter la règle OIDC de l'entreprise ou faire l'objet d'une dérogation (`architecture#q31`).

## Évolutions de contrat

À définir par l'architecte : les contrats de la plateforme (connexion, espaces, jetons, repositories liés) ne sont pas encore listés (`architecture#q33`).

## Terminé quand

1. Un compte GitHub hors de l'organisation de l'entreprise est refusé sans voir aucun espace (`req-041#ac2`).
2. Un membre habilité pour le trigramme d'agf-studio entre dans son espace, et une personne sans habilitation lit qu'il faut la demander (`req-042#ac1`, `req-042#ac3`).
3. Un jeton du code qui donne un droit d'écriture est refusé sans rien enregistrer (`req-043#ac2`).
4. L'espace ne lie que les repositories choisis par le tech lead, chacun avec son rôle (`req-044#ac1`, `req-044#ac2`).
5. La date d'expiration de chaque jeton est visible des membres de l'espace (`req-045#ac1`).

## Décisions
