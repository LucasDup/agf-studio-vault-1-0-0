---
id: sty-057
type: story
title: "Chaque jeton GitLab montre sa date d'expiration, l'avertissement à 14 jours, l'état expiré et l'état à saisir de nouveau"
status: done
template_version: 1
requirements: [req-045, req-043]
depends_on: [sty-049, sty-055]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-057 · Chaque jeton GitLab montre sa date d'expiration, l'avertissement à 14 jours, l'état expiré et l'état à saisir de nouveau

## Description

Un membre de l'espace démo voit la date d'expiration des deux jetons GitLab, est prévenu à 14 jours de l'échéance avec un accès au remplacement, et voit qu'un jeton qui ne se déchiffre plus est à saisir de nouveau (`req-045`, `req-043`).

## Critères d'acceptation

- `req-045#ac1` « La date d'expiration est visible »
- `req-045#ac2` « Un jeton proche de l'échéance déclenche l'avertissement »
- `req-045#ac3` « Pas d'avertissement hors du délai »
- `req-045#ac4` « Un jeton expiré »
- `req-045#ac5` « Un jeton sans date d'expiration »
- `req-045#ac6` « Les bornes du délai d'avertissement »
- `req-045#ac7` « Un jeton qui expire aujourd'hui »
- `req-043#ac8` « Un jeton qui ne se déchiffre plus »

## À préserver

- À ne pas modifier : la saisie et les refus des jetons (sty-055).
- À ne pas modifier : la valeur d'un jeton n'est jamais affichée, même pour un jeton à saisir de nouveau.

## Références

- adr-019 — la version de la clé de chiffrement d'un jeton
- contrat space-gitlab-tokens (`space-gitlab-tokens.yaml`) — état, `expiresOn` et `expiringSoon` de chaque jeton
- `sc-013`, `sc-013#st3`, `sc-013#st5`, `sc-013#st6`, `sc-013#st8`, `sc-013#st16`
- ftr-007 — le délai de 14 jours est confirmé par le product owner `[déclaré]` (req-045)
- experience#d7 — une date s'affiche en JJ/MM/AAAA

## Décisions

- **d2** · 2026-11-01 · Verdict global : bon — Sept critères d'expiration plus indéchiffrable sont couverts, bornes locales 0/14/15 jours et sans expiration explicites, anciennes clés conservées distinguées des clés indisponibles ; avertissement dès l'ouverture de l'espace exigé par req-045#ac2.
  - Raison : Revue indépendante de la préparation existante, checklist et références lues. Corrections bornées de cette séance explicitement déclarées dans ftr-007#d17 et acceptées par l'orchestrateur ; aucune preuve d'implémentation prétendue.
  - Remplace : sty-057#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d3** · 2026-11-01 · Passage au statut ready confirmé pour les stories de ftr-007 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d4** · 2026-11-02 · [mesure] Verdict global : bon — req-045#ac1 à ac7 et req-043#ac8 sont vérifiés sur agf-studio-back@a56d828 et agf-studio-front@8baf696 : dates JJ/MM/AAAA, avertissement et accès au remplacement dès l'ouverture, bornes locales 15/14/0 jours, expiration passée, absence de date, et état à saisir de nouveau quand la clé est indisponible ou la donnée invalide. Les anciennes clés encore disponibles restent lisibles. Les valeurs secrètes ne sont pas affichées.
  - Raison : Revue de livraison de l'arbre intégré fondée sur gitlab_final_review, revue indépendante des candidats acceptée par l'orchestrateur, puis mes vérifications combinées réelles dans /tmp/agf-gitlab-integration : 16 groupes desktop, tests du service des credentials et de l'interface, scénario de contexte de chiffrement invalide, zéro violation axe à 1280 px. La correction CSS b2d95e5 utilise un token existant. Aucune seconde revue indépendante ou validation humaine prétendue. Périmètre bureau prd#d52 ; aucun runtime partagé ou droit de main protégé prouvé. La story ne sera pas remodelée après done.
  - Décidé par : reviewer
- **d5** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
