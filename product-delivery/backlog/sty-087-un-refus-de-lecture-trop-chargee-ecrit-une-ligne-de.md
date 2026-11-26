---
id: sty-087
type: story
title: "Un refus de lecture trop chargée écrit une ligne de journal sans pile et le front attend Retry-After avant de relire"
status: done
template_version: 1
requirements: []
depends_on: []
role: builder
repositories:
  - agf-studio-back
  - agf-studio-front
---

# sty-087 · Un refus de lecture trop chargée écrit une ligne de journal sans pile et le front attend Retry-After avant de relire

## Description

Quand le limiteur de lectures de la méthode refuse une lecture, le journal du back end reste lisible et le front ne relance pas aussitôt ; la story ne concerne que la robustesse de la livraison sous charge, aucun requirement ne décrit ce comportement.

## Critères d'acceptation

1. **Un refus écrit une ligne de journal par cause et par seconde, sans pile** (`sty-087#c1`)
   **Étant donné** le limiteur de lectures de la méthode saturé, et cent lectures refusées en une seconde pour la même cause
   **Quand** le back end refuse ces lectures par un 503
   **Alors** le journal du back end reçoit au plus une ligne pour cette cause pendant cette seconde
   **Et** cette ligne ne contient aucune pile d'erreur

2. **La cause du refus reste lisible dans le journal** (`sty-087#c2`)
   **Étant donné** quatre refus de causes différentes : places de processus pleines, file pleine, agrégations de vaults pleines, échéance dépassée
   **Quand** le back end les refuse
   **Alors** la ligne de journal de chaque refus nomme sa cause parmi ces quatre
   **Et** aucune ligne ne contient un jeton ni une valeur de secret

3. **La réponse 503 garde sa cause et son Retry-After** (`sty-087#c3`)
   **Étant donné** une lecture refusée par le limiteur
   **Quand** le client reçoit la réponse
   **Alors** la réponse est un 503 avec l'en-tête `Retry-After`, comme avant cette story
   **Et** le corps de la réponse n'est pas changé

4. **Le front attend Retry-After avant de relire** (`sty-087#c4`)
   **Étant donné** une page d'accueil dont la lecture reçoit un 503 avec `Retry-After: 5`
   **Quand** le front doit relire
   **Alors** il n'envoie aucune nouvelle requête avant 5 secondes
   **Et** il montre l'état « occupé » sans message d'erreur bloquant, puis relit une seule fois

5. **Sans Retry-After, le front recule** (`sty-087#c5`)
   **Étant donné** un 503 sans en-tête `Retry-After`
   **Quand** le front doit relire
   **Alors** il attend au moins 5 secondes `[hypothèse]` avant la relecture suivante
   **Et** il n'enchaîne jamais deux relectures sans délai

## À préserver

- À ne pas modifier : les valeurs du limiteur (places, file, agrégations), les échéances (adr-015, adr-011) et le code de réponse des lectures.
- À ne pas modifier : la règle « complet ou indisponible », aucun résultat partiel n'est rendu.

## Références

- adr-015 — le limiteur unique de lectures de la méthode et ses refus
- adr-011 — l'exception de 20 s pour deux lectures locales
- architecture#d99 — la mesure à dix espaces et la solution de fond
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/method/AgfMethodProcessLimiter.java` — le limiteur qui refuse les lectures

## Décisions

- **d1** · 2026-11-01 · [hypothèse] Sans en-tête Retry-After, le front attend au moins 5 secondes avant de relire (sty-087#c5) ; 5 s est la valeur du Retry-After que le back end envoie aujourd'hui. À confirmer par le product owner à la revue de la story.
  - Raison : Mesure du 2026-11-01 : chaque 503 du limiteur portait Retry-After: 5 ; la valeur par défaut du front en reprend le même ordre de grandeur.
  - Décidé par : analyst
- **d2** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (confiance du product owner, 2026-11-01)
  - Décidé par : analyst (confiance du product owner, 2026-11-01)
- **d3** · 2026-11-01 · Périmètre arrêté après la revue : les refus du limiteur sur les lectures d'accueil (reprise, question) et sur le graphe d'un artefact, trois routes où la mesure du 2026-11-01 a vu l'inondation du journal, relèvent de cette story. Les autres routes alimentées par le même limiteur (historique, repositories, journal des décisions, vue d'ensemble, liste, artefact, diff) feront l'objet d'une story de suite. Un échec réel de lecture qui n'est pas un refus du limiteur garde son avertissement avec sa pile.
  - Raison : Revue indépendante du back (rapport 84) : la story parle du limiteur, qui est unique pour toutes les routes ; le product owner a délégué ce choix (« Je te fais confiance »).
  - Décidé par : analyst (confiance du product owner, 2026-11-01)
- **d4** · 2026-11-01 · Preuves et exceptions pour le passage à done. [observé] Back (4c2f48e, 757 tests, 0 échec) : c1 et c2 prouvés par RefusalLogTest et par RefusalLogEndToEndTest sur le vrai chemin du gestionnaire d'erreurs (cent refus en une seconde donnent au plus une ligne, sans pile, aucune au niveau ERROR, canari absent) ; les causes échéance dépassée et file pleine sont produites par le vrai limiteur dans HomeReadCoordinatorCauseTest ; c3 par une comparaison sur le fil du statut, de Retry-After et du corps. Front (9c2c474, 455 tests du profil compact et 2 du profil large, 0 échec) : c4 par une attente exacte de 2, 5 et 9 secondes, c5 par l'attente de 5 secondes sans en-tête, plafond de 60 s et nettoyage à la destruction. Revue indépendante des deux branches (rapports 84) puis corrections (rapports 85). Exceptions acceptées [déclaré] : la cause « places de processus pleines » nomme le rejet du pool de lecture du coordinateur, car le limiteur n'expose pas d'événement distinct pour la saturation de ses quatre places (documenté dans Javadoc) ; le front ne traite le 503 occupé que pour la lecture d'accueil, pas pour la question ; les routes historique, repositories, journal des décisions, vue d'ensemble, liste, artefact et diff passent encore par une pile à chaque refus, story de suite ; la valeur de 5 secondes de c5 reste une [hypothèse] (sty-087#d1).
  - Raison : Passage à done après fusion de back 4c2f48e et front 9c2c474 sur main.
  - Décidé par : analyst
- **d5** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (mandat du product owner, après revue indépendante)
  - Décidé par : analyst (mandat du product owner, après revue indépendante)
