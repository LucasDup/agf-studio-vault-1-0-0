---
id: sc-014
type: screen
title: "Relecture des changements"
status: draft
template_version: 1
journeys: [jrn-013, jrn-014]
prototype: null
---

# sc-014 · Relecture des changements

## Rôle

Relire très simplement les changements proposés, puis cliquer sur « OK » (`cap-super-agent#d4`)

## Accès depuis

La conversation (sc-010), quand l'agent propose des changements

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Conflit que l'agent ne sait pas résoudre | Message d'état du conflit ; rien n'est fusionné ; la conversation reste ouverte (`prd#d30`) |
| st2 | Contrôle en échec avant la fusion, ID en double compris | Message d'état qui dit ce qui bloque ; rien n'est fusionné ; l'agent corrige avant un nouvel « OK » (`adr-049`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des artefacts touchés | `change-review-artifacts` |
| Diff d'un artefact | `change-review-diff` |
| Bouton OK | `change-review-ok-button` |
| Message de conflit | `change-review-conflict-message` |
| Message de contrôle en échec | `change-review-check-error-message` |
