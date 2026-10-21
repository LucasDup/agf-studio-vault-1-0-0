---
id: sty-024
type: story
title: "« OK » fusionne les changements dans la branche principale du vault avec l'identité de celui qui clique"
status: draft
template_version: 3
requirements: [req-049]
depends_on: [sty-023]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-024 · « OK » fusionne les changements dans la branche principale du vault avec l'identité de celui qui clique

## Description

Un participant clique « OK » dans l'écran de relecture et retrouve les changements dans le vault de son espace, après le contrôle de cohérence, sans rien fusionner avant ce clic, vers `req-049#ac2` et `req-049#ac3`.

## Critères d'acceptation

- `req-049#ac2` — dans la tranche locale, le seul participant est l'utilisateur du poste ; la preuve avec un participant invité attend la tranche partagée (`ftr-002#q2`)
- `req-049#ac3`

1. **La branche principale est ramenée dans la conversation et le contrôle passe avant la fusion** (`sty-024#c1`)
   **Étant donné** une conversation aux changements valides, sans conflit ni identifiant en double
   **Quand** un participant clique « OK »
   **Alors** la branche principale du vault est ramenée dans la branche de la conversation et le contrôle de cohérence d'agf-method passe
   **Et** la branche de la conversation est fusionnée dans la branche principale du clone de l'espace
2. **La fusion se fait dans le clone du poste, sans push** (`sty-024#c2`)
   **Étant donné** le profil local, sans jeton GitLab
   **Quand** la fusion est faite
   **Alors** aucune branche ni aucun commit n'est poussé vers un remote
   **Et** la branche de la conversation est supprimée
3. **La page de l'artefact montre l'artefact fusionné** (`sty-024#c3`)
   **Étant donné** une conversation fusionnée par « OK »
   **Quand** l'utilisateur ouvre la page de l'artefact touché
   **Alors** la page montre le contenu fusionné, sans actualisation manuelle
4. **Deux « OK » en même temps ne se fusionnent pas ensemble** (`sty-024#c4`)
   **Étant donné** deux conversations de l'espace dont les participants cliquent « OK » au même moment
   **Quand** les deux fusions démarrent
   **Alors** une seule fusion tourne à la fois dans l'espace
   **Et** l'autre attend puis se fait avec la branche principale mise à jour

## Limites

- À ne pas modifier : les repositories de code, qui ne sont jamais écrits.

## Références

- adr-048 — seul le back end fait les commits et fusionne
- adr-049 — la branche principale est ramenée avant chaque fusion
- adr-053 — fusion dans le clone du poste, sans push
- contrat conversation-review (`conversations.yaml`) — route de « OK »
- `experience#sc14`
- ftr-002#q2 — preuve de l'identité avec un participant invité
- ftr-002#q1 — fusion après résolution d'un conflit par l'agent
