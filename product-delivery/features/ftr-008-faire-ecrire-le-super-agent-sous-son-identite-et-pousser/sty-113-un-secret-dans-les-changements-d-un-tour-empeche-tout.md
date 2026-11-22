---
id: sty-113
type: story
title: "Un secret dans les changements d'un tour empêche tout commit et le dit sans le montrer"
status: in-progress
template_version: 4
requirements: [req-059]
depends_on: [sty-109, sty-100, sty-110, sty-117]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-113 · Un secret dans les changements d'un tour empêche tout commit et le dit sans le montrer

## Description

Un membre dont le super agent a écrit un secret dans les changements d'un tour apprend, à la fin du tour, qu'un secret a été trouvé et qu'aucun commit n'a été fait, sans que le secret soit montré, vers `req-059`.

## Critères d'acceptation

- `req-059#ac11` « Un secret dans les changements »

1. **Tout secret connu du back end est reconnu** (`sty-113#c1`)
   **Étant donné** des changements qui contiennent, chacun à son tour, le jeton de la session, le jeton du vault, le jeton du code, le secret du pod ou un motif de secret reconnu
   **Quand** le tour se termine
   **Alors** aucun commit n'est fait

2. **Le secret n'est montré nulle part** (`sty-113#c2`)
   **Étant donné** un secret trouvé dans un fichier, y compris dans le nom du fichier
   **Quand** la conversation le dit
   **Alors** la refusal `secret-found` ne porte ni chemin ni extrait
   **Et** ni la réponse, ni l'opération, ni le journal ne contiennent le secret ni un nom de fichier qui le porte

3. **La conversation le dit à la fin du tour, sans attendre la relecture** (`sty-113#c3`)
   **Étant donné** un tour terminé dont les changements contiennent un secret
   **Quand** le tour se termine
   **Alors** l'opération du tour porte la refusal `secret-found`, lue par `secret-scan` de l'auxiliaire 1.3.0, avant que l'utilisateur demande une relecture
   **Et** une relecture demandée ensuite reste refusée avec la même refusal tant que le secret est dans les changements

4. **Les changements sans secret ne sont pas gênés** (`sty-113#c4`)
   **Étant donné** des changements qui contiennent un texte proche d'un secret mais qui n'en est pas un, comme un identifiant de commit
   **Quand** le tour se termine
   **Alors** la relecture et l'approbation se passent comme avant

## Limites

- À ne pas modifier : la relecture exacte, l'approbation et le commit déterministe de sty-100 quand il n'y a aucun secret.
- À ne pas modifier : le profil éphémère, dont le contrôle des secrets dit déjà le fichier et la vérification qui l'a refusé.
- Le jeton de la session n'est pas remis à l'auxiliaire : sa reconnaissance repose sur le motif `github_pat_` du jeton accepté `[hypothèse]`.
- La refusal `secret-found` n'est écrite que pour les opérations de tour et de relecture ; l'approbation garde son refus actuel `secret-detected`.
- Avec une image auxiliaire antérieure à 1.3.0, `secret-scan` n'existe pas : le secret est dit à la relecture, avec le même code.

## Références

- sc-010#st4, sc-010#st21
- adr-025 — avant chaque commit, le diff est contrôlé contre tous les jetons que le back end connaît et contre les secrets reconnus ; un diff qui en contient un est refusé
- adr-019 — masque des secrets reconnus
- sty-100 — l'approbation refuse un secret détecté sans créer de commit
- interface conversations (`conversations-v2-connected-v1.json`) — code `secret-found`, appliqué par sty-110
- interface git-auxiliary (`git-auxiliary-secret-scan-1.3.0.yaml`) — lecture `secret-scan`, appliquée par sty-117
- ftr-008#d9, ftr-008#d17
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/auxiliary/runtime/AuxiliaryRepository.java` — `rejectSecrets` reconnaît les motifs de jetons et les secrets que l'auxiliaire porte, au moment de la relecture et de l'approbation
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeConversations.java` — `failed` range `secret-detected` sous la cause `review-outdated` : l'utilisateur ne voit pas qu'un secret est en cause
- `agf-studio-front:src/app/runtime/runtime-tracer.store.ts` — un refus `secret-detected` invalide la relecture avec un message générique

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-008 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)

## Questions ouvertes
