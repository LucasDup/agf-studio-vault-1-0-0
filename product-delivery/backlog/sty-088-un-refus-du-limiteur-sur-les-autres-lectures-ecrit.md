---
id: sty-088
type: story
title: "Un refus du limiteur sur les autres lectures écrit une ligne de journal sans pile"
status: done
template_version: 1
requirements: []
depends_on: []
role: builder
repositories:
  - agf-studio-back
---

# sty-088 · Un refus du limiteur sur les autres lectures écrit une ligne de journal sans pile

## Description

Suite de sty-087 : les refus d'admission et les échéances des lectures de l'historique, des repositories, du journal des décisions, de la vue d'ensemble, de la liste, de l'artefact et du diff écrivent encore une pile d'erreur ; cette story ne concerne que la robustesse de la livraison sous charge et préserve les causes à travers les adaptations existantes, sans modifier leurs capacités ni leurs échéances, aucun requirement ne décrivant ce comportement.

## Critères d'acceptation

1. **Un refus du limiteur écrit au plus une ligne par cause et par seconde, sans pile, sur chacune de ces lectures** (`sty-088#c1`)
   **Étant donné** une admission saturée ou une échéance de lecture atteinte, et cent lectures refusées en une seconde pour la même cause sur l'une des routes historique, repositories, journal des décisions, vue d'ensemble, liste, artefact ou diff
   **Quand** le back end refuse ces lectures par un 503
   **Alors** le journal reçoit au plus une ligne pour cette cause pendant cette seconde, qui nomme la cause
   **Et** cette ligne ne contient aucune pile d'erreur ni aucun jeton

2. **La réponse 503 de chaque route est inchangée** (`sty-088#c2`)
   **Étant donné** une lecture refusée par le limiteur sur l'une de ces routes
   **Quand** le client reçoit la réponse
   **Alors** le statut, l'en-tête `Retry-After`, le code et le corps sont ceux d'avant cette story

3. **Un échec réel de lecture garde sa pile** (`sty-088#c3`)
   **Étant donné** une lecture de l'une de ces routes qui échoue pour une raison qui n'est pas un refus du limiteur
   **Quand** le back end répond 503
   **Alors** le journal garde l'avertissement avec sa pile

## À préserver

- À ne pas modifier : les valeurs du limiteur, les échéances et la règle « complet ou indisponible ».
- À ne pas modifier : le mécanisme de journal limité de sty-087, réutilisé tel quel.

## Références

- sty-087 — le mécanisme de journal limité par cause et par seconde, et sa décision de périmètre (sty-087#d3)
- adr-015 — le limiteur unique de lectures de la méthode et ses refus

## Décisions

- **d1** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par agent orchestrateur, délégation explicite de l’utilisateur
  - Décidé par : agent orchestrateur, délégation explicite de l’utilisateur
- **d2** · 2026-11-01 · [document] Verdict global : excellent — la revue indépendante de livraison accepte agf-studio-back@b4789f4 : sty-088#c1 est vérifié par cent refus par cause sur chacune des sept lectures, sans pile ni token, avec reprise du budget à la seconde suivante ; sty-088#c2 par les réponses 503 complètes et Retry-After inchangés ; sty-088#c3 par les vrais échecs conservant leur avertissement et leur pile. [mesure] Les 80 classes de test concrètes couvrent 779 tests, sans échec ni erreur, avec trois tests ignorés faute de leur environnement spécifique ; ces tests ne portent pas les critères de sty-088. La première exécution complète a été interrompue après 73 rapports terminés ; les sept autres classes ont été exécutées séparément sur le même code inchangé. La construction et le contrôle des différences passent. [observé] L’intégration locale acceptée par l’orchestrateur place main à b4789f4 ; aucun envoi distant. La story conserve son template actuel après clôture.
  - Raison : Revue indépendante backend_review et vérification de clôture : /tmp/agf-sty088-review/summary.json et junit, /tmp/agf-sty088-remaining.log, /tmp/agf-sty088-build.log ; les tests ReadRefusalLogTest couvrent directement les trois critères, les tests du limiteur et de l’adaptateur vérifient la propagation des causes assainies.
  - Décidé par : reviewer
- **d3** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
