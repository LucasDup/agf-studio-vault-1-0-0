---
id: opp-032
type: opportunity
title: "Lire l'interface dans la langue et les mots du métier"
status: new
horizon: null
template_version: 1
capabilities:
  - cap-interface
outcomes: []
---

# opp-032 · Lire l'interface dans la langue et les mots du métier

## Besoin

Un product owner novice lit une interface en français qui lui parle en anglais, en capitales et en jargon : types et statuts (ACCEPTED, SUPERSEDED, IN-PROGRESS), compteurs 8 / 45 / 53 sans légende, IDs sans titre à côté, dossiers de Product Delivery nommés par leur slug, vocabulaire mêlé (vault, artefact, Product Knowledge, Repositories liés), première question à poursuivre en jetons GitLab et MongoDB `[observé]`.
Il voudrait comprendre l'écran sans connaître la méthode : des mots du métier, un titre à côté de chaque ID, de quoi dire ce que compte un compteur `[hypothèse]`.
Le design décide aujourd'hui que types, statuts, IDs et chemins de la méthode s'écrivent tels quels, en capitales pour les pastilles (`design#cp1`) `[document]` ; cette demande le met en question pour un lecteur non technique, sans que le design l'ait tranchée `[hypothèse]`.
La capability qui porte ce besoin est cap-interface `[hypothèse]`.
Trois points ne sont pas connus, à demander au product owner d'agf-studio (un type d'artefact `opportunity` ne porte pas de section de questions) :

- si les statuts et les types s'affichent traduits ou restent les mots de la méthode avec une aide au survol ;
- quels mots du métier remplacent le jargon, et qui les arrête (le product glossary ou le design) ;
- si le jargon d'une question à poursuivre se corrige à l'écran ou à la source, dans l'artefact.

Voir aussi : opp-009 (abandonnée : l'anglais), opp-013, opp-030.

## Demandes identifiées

- **2026-10-31** · Product owner novice, agf-studio · revue du premier usage de l'application réelle (`src-014`, § 2, § 4 et § 6.3) : types et statuts « en anglais et en capitales dans une interface en français », compteurs sans explication, noms de dossiers au lieu de titres, mélange de vault, artefact et Product Knowledge ; proposition : « types et statuts en français, titre à côté de chaque ID, infobulle sur chaque compteur ». `[document]`
