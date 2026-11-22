---
id: sty-118
type: story
title: "La rotation d'un jeton du vault remplacé suit l'ordre d'adr-025 et sonde le nouveau jeton avant toute suppression"
status: in-progress
template_version: 4
requirements: []
depends_on: [sty-109, sty-103, sty-104, sty-117]
role: builder
repositories: [agf-studio-back]
---

# sty-118 · La rotation d'un jeton du vault remplacé suit l'ordre d'adr-025 et sonde le nouveau jeton avant toute suppression

## Description

Mise en place sans requirement : sty-112 ne peut refuser « OK » pour un jeton du vault remplacé tant que le runtime ne détecte pas l'écart des empreintes et ne remet pas les jetons courants à l'auxiliaire dans l'ordre d'adr-025, en sondant le nouveau jeton avant de supprimer le pod.

## Critères d'acceptation

1. **Un jeton remplacé est détecté par l'empreinte de la dernière remise** (`sty-118#c1`)
   **Étant donné** un pod dont l'agrégat garde les empreintes `gitlab-vault` et `gitlab-code` de sa dernière remise de jetons (sty-109)
   **Quand** le runtime recalcule l'empreinte du jeton courant avec le secret du pod et la compare
   **Alors** il dit un jeton remplacé quand elles diffèrent, ou quand l'empreinte gardée manque
   **Et** la rotation de `sty-118#c2` n'est lancée que par cette comparaison

2. **La rotation suit l'ordre d'adr-025, la sonde avant la sauvegarde** (`sty-118#c2`)
   **Étant donné** un jeton du vault remplacé
   **Quand** la rotation s'exécute
   **Alors** le CLI est arrêté avec preuve de son arrêt terminal, puis l'auxiliaire est relancé en mode reprise avec les jetons courants, une nouvelle génération et un nouvel identifiant de remise, puis le fence est émis, puis la lecture `remote-probe` vérifie le nouveau jeton
   **Et** seulement si la sonde dit `accepted`, pending-push puis le commit de travail de la ref `agf-studio/conv-{id}/draft` sont poussés et le pod est supprimé

3. **Une sonde refusée ou sans réponse ne supprime rien** (`sty-118#c3`)
   **Étant donné** une rotation dont la sonde dit `refused`, `unreachable` ou ne répond pas
   **Quand** la rotation s'arrête
   **Alors** le pod et le travail non poussé sont gardés et rien n'est supprimé
   **Et** le résultat dit « refusé » pour `refused`, et « inconnu, à rejouer » pour les deux autres

4. **Le runtime passe de recovering à suspended ou unavailable** (`sty-118#c4`)
   **Étant donné** une rotation dont le travail est sauvegardé et le pod supprimé
   **Quand** le journal enregistre l'état du runtime
   **Alors** la conversation n'est plus `recovering` mais `suspended`, ou `unavailable` que la reprise admet déjà, par un chemin du journal qui n'existait pas

5. **Une reprise ne perd pas un travail gardé** (`sty-118#c5`)
   **Étant donné** un pod gardé avec du travail non poussé après une sonde refusée
   **Quand** une reprise de la conversation est demandée
   **Alors** elle est refusée en 409 tant que ce travail n'est pas poussé
   **Et** le travail non poussé est encore dans le pod

6. **Une image antérieure à 1.3.0 n'est pas pivotée** (`sty-118#c6`)
   **Étant donné** un auxiliaire dont l'étiquette d'image est antérieure à 1.3.0, sans `remote-probe`
   **Quand** un jeton remplacé est détecté
   **Alors** la rotation n'est pas lancée et le pod est gardé inchangé
   **Et** le résultat dit « bloqué » pour un jeton remplacé

## Limites

- À ne pas modifier : la rétention du pod, la fermeture explicite et la rotation d'origine de sty-104 ; cette tranche s'appuie sur elles et ne les change pas.
- La route de reprise (`POST resumptions`) est celle de sty-103 ; cette tranche ne la décrit pas, elle ne fait que la refuser tant qu'un travail gardé n'est pas poussé.
- Le refus de « OK » qui lance la rotation et la refusal publique sont sty-112 ; le rattachement de la conversation à une nouvelle session est sty-114.
- L'activation du profil complet de ftr-008 exige l'image 1.3.0 `[hypothèse]`.

## Références

- adr-025 — « Redémarrages » : un pod dont un jeton GitLab a changé suit la séquence de reprise de l'auxiliaire ; un auxiliaire en mode reprise n'accepte que fence
- adr-027 — arrêt terminal du CLI avant toute reprise
- adr-028 — le fence incrémente la génération sans relancer l'auxiliaire
- interface conversations (`conversations-v2-connected-v1.json`) — règle `replacementRotation`
- interface git-auxiliary (`git-auxiliary-secret-scan-1.3.0.yaml`) — lecture `remote-probe`, appliquée par sty-117
- sty-103 — reprise d'une opération durable et route de reprise
- sty-104 — suspension, commit de travail sur la ref `draft` et rotation d'origine
- sty-109 — écriture des empreintes et de l'identifiant de remise
- ftr-008#d13, ftr-008#d19, ftr-008#d22, ftr-008#d23
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeConversations.java` — `refs` passe une carte vide d'empreintes ; aucune comparaison n'existe

## Décisions

- **d1** · 2026-11-05 · adr-028 remplace adr-024 (acceptée le 2026-11-05) ; les règles citées sont inchangées, seul l'ordre de la clôture change. Décidé par : Analyst.
  - Raison : adr-024 est devenu superseded à l'acceptation d'adr-028 (VLT-07) ; la citation du ticket suit l'ADR en vigueur.
  - Décidé par : analyst
- **d2** · 2026-11-05 · adr-030 et architecture#d117 (2026-11-05) nomment la ref de travail agf-studio/conv-{id}/draft ; le texte est aligné, le critère ne change pas.
  - Raison : [document] adr-030 (accepté) et architecture#d117 (2026-11-05) : la ref « wip » devient la ref agf-studio/conv-{id}/draft. Seul le vocabulaire du texte vivant change.
  - Décidé par : analyst
- **d3** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-008 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d4** · 2026-11-22 · La sonde `remote-probe`, l'identifiant de remise d'une relance, le garde-fou de l'image 1.3.0, le 409 d'une reprise tant qu'un travail gardé n'est pas poussé et « une empreinte gardée absente vaut jeton remplacé » s'ajoutent à la rotation livrée par sty-104, sans la refaire. La rotation lancée dans un tour continue de finir sur un pod neuf après une sonde acceptée, pour que le tour se poursuive ; la rotation que lance un « OK » (sty-112) finit sur un pod supprimé, runtime suspended ou unavailable, comme le dit la règle `replacementRotation` du supplément, et sty-118#c4 s'applique à elle. La limite « à ne pas modifier la rotation d'origine de sty-104 » se lit ainsi : son ordre et sa fin sur un pod neuf dans un tour ne changent pas.
  - Raison : [observé] Lu dans agf-studio-back main 13b5406, non exécuté : la story, écrite le 2026-11-05, cite un code sans comparaison d'empreintes, alors que sty-104 compare depuis les empreintes dans un tour (RuntimeConversations.rotateIfChanged) et finit sa rotation sur un pod neuf, ce qu'affirme RuntimeRotationTest. Le back-end n'appelle pas remote-probe, une empreinte gardée absente n'est jamais jugée remplacée, l'identifiant de remise n'est écrit qu'à l'ouverture et aucun 409 n'existe pour un travail gardé.
  - Alternatives écartées : Toute rotation finit sur un pod neuf : écartée, elle change la phrase « Après (5) » du supplément et le parcours du client de sty-112. Toute rotation finit sur un pod supprimé, comme la story l'écrit : écartée, elle change ce que sty-104 a livré et interrompt le tour.
  - Décidé par : product owner (options par défaut proposées par le coordinateur, acceptées le 2026-11-22 ; écrite par le coordinateur avec son accord)
