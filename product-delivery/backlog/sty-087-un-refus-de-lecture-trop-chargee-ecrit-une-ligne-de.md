---
id: sty-087
type: story
title: "Un refus de lecture trop chargée écrit une ligne de journal sans pile et le front attend Retry-After avant de relire"
status: draft
template_version: 4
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

## Limites

- À ne pas modifier : les valeurs du limiteur (places, file, agrégations), les échéances (adr-015, adr-011) et le code de réponse des lectures.
- À ne pas modifier : la règle « complet ou indisponible », aucun résultat partiel n'est rendu.

## Références

- adr-015 — le limiteur unique de lectures de la méthode et ses refus
- adr-011 — l'exception de 20 s pour deux lectures locales
- architecture#d99 — la mesure à dix espaces et la solution de fond
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/method/AgfMethodProcessLimiter.java` — le limiteur qui refuse les lectures
