---
id: sty-152
type: story
title: "Les types vivants de l'aide et le contrôle de la conversation suivent la règle d'acceptation de la méthode"
status: in-progress
template_version: 4
requirements: [req-083]
depends_on: [sty-149]
role: builder
repositories: [agf-studio-back]
---

# sty-152 · Les types vivants de l'aide et le contrôle de la conversation suivent la règle d'acceptation de la méthode

## Description

L'aide de la méthode marque comme vivants les types dont la règle d'identifiant est `living`, et le contrôle de la conversation applique la règle d'acceptation de la méthode de sty-149 au lieu d'une liste de versions (req-083, adr-031).

## Critères d'acceptation

- `req-083#ac2` « Comprendre le cycle d'un artefact »
  Les statuts et transitions expliqués restent ceux de la méthode ; seul le marquage vivant d'un type change.

1. **Les types vivants de l'aide viennent de la règle d'identifiant de la méthode** (`sty-152#c1`)
   **Étant donné** un registre dont les types `prd` et `design` ont l'`id_rule` `living` et dont le type `requirement` a l'`id_rule` `numbered`
   **Quand** l'aide de la méthode envoie les types
   **Alors** `prd` et `design` sont marqués vivants et `requirement` ne l'est pas, et un type de `id_rule` `living` que le back end ne connaissait pas l'est aussi
   **Et** aucune mention « (document vivant) » d'un fichier d'aide n'entre dans ce marquage
2. **Le contrôle de la conversation accepte et refuse selon la règle de la 0.13.0** (`sty-152#c2`)
   **Étant donné** le vault d'une conversation et la méthode lancée par le contrôle
   **Quand** le contrôle de la conversation vérifie la méthode
   **Alors** il réussit quand la méthode lancée et `agf-method/manifest.toml` du vault annoncent chacun `0.13.0` ou plus, y compris `0.14.0` et une version plus récente de même forme
   **Et** il échoue comme `method-incompatible` quand la méthode lancée annonce `0.12.0`, et de même quand `agf-method/manifest.toml` du vault annonce `0.12.0`
   **Et** il ne compare la version à aucune liste écrite dans le back end
3. **Le contrôle exige encore `prd` parmi les types de questions** (`sty-152#c3`)
   **Étant donné** une méthode acceptée par le point précédent dont l'ensemble des types qui portent des questions ne contient pas `prd`
   **Quand** le contrôle de la conversation vérifie la méthode
   **Alors** le contrôle échoue comme `method-incompatible`, comme aujourd'hui

## Limites

- À ne pas modifier : le chemin du document de produit et la compétence `agf-prd` que le contrôle attend, les libellés et les descriptions des types dans l'aide, les agents de l'aide.
- À ne pas modifier : le registre et la règle d'acceptation eux-mêmes (sty-149), qu'elle applique sans les redéfinir.
- Non spécifié ici : le contrat de l'API et les lignes de progression.

## Références

- adr-031 — la règle d'acceptation ; la story ne démarre qu'avec adr-031 `accepted`
- sty-149 — le registre et la règle d'acceptation que cette story applique
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/method/MethodHelpProjection.java` — le marquage vivant, déduit aujourd'hui des mots « (document vivant) » de l'aide
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/local/LocalWorkflowChecks.java` — l'attestation de la méthode du contrôle de la conversation
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/local/LocalWorkflowChecksTest.java` — les tests de cette attestation, qui nomment les versions 0.11.0 et 0.12.0

## Décisions

- **d1** · 2026-11-11 · Cette story est au backlog, ne change aucun contrat et sort de sty-149 (finding de la revue sur la taille) : elle porte le marquage vivant de l'aide, qui vient de la règle d'identifiant `living` de la méthode (ids patterns), et le contrôle de la conversation, testé contre la règle d'acceptation de sty-149 (paquet et vault en 0.13.0 ou plus).
  - Raison : Découpage décidé par la coordination après la revue indépendante ; applique la décision de la spécification en stories du backlog.
  - Décidé par : coordination
- **d2** · 2026-11-11 · Verdict global : bon — relecture indépendante R03a du 2026-11-11 de sty-152, à contexte neuf et en lecture seule, second tour à c0b1c7e après « fix first » à 250c72f : aucun constat critique ni élevé ne reste ; les six lignes de revue du passage à ready tiennent. Note mineure laissée telle quelle : sty-152#c3 est vrai avant la story, c'est une garde contre une régression. Verdict du reviewer, consigné par l'exécution headless depuis la revue R03a ; le niveau « bon » est celui que findings.md donne à ces constats, la revue ne nommant pas le niveau de la story.
  - Raison : Revue R03a : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d3** · 2026-11-11 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
