---
id: bug-005
type: bug
title: "Deux boutons ouvrent la conversation sur l'accueil quand elle est disponible"
status: draft
template_version: 3
severity: P3
requirements: []
depends_on: []
---

# bug-005 · Deux boutons ouvrent la conversation sur l'accueil quand elle est disponible

## Description

Sur l'accueil d'un espace (sc-002) où la conversation éphémère est disponible, deux boutons font la même chose : « Ouvrir la conversation » dans la page, sous « Quelle est la suite ? », et « Conversation » dans le coin `[observé]`.
Un nouveau venu se demande si les deux diffèrent.
Attendu : une seule entrée vers la conversation sur l'accueil `[hypothèse]` ; le design écrit qu'une même chose écrite deux fois avec deux styles est un défaut, pour les pastilles, les lignes et les messages d'état, et ne dit rien des boutons `[document]` (« Principes de design », `design#d7`).
Sévérité P3 `[hypothèse]` : rien n'est bloqué, la confusion est mineure.

## Reproduction

1. Démarrer le back end avec la conversation éphémère allumée (`agf-studio.runtime=local-ephemeral`), ouvrir l'accueil d'un espace.
2. Compter les boutons qui ouvrent la conversation.
3. Obtenu : deux, « Ouvrir la conversation » dans la page et « Conversation » au coin `[observé]`. Attendu : un seul.

La revue du 2026-10-31 a vu les deux boutons ; la lecture du code du front sur `main` montre que la page affiche son bouton quand la conversation est éphémère et que la conversation latérale pose son lanceur dans le coin, sans qu'aucun des deux ne cède la place à l'autre `[observé]`.
Elle n'a pas été rejouée dans un navigateur, la conversation éphémère demandant Docker et un jeton.
Dans le profil local par défaut, où la conversation est éteinte, la page affiche sa zone de saisie et le coin ne porte pas de bouton : le cas de la revue ne se reproduit pas à l'identique `[observé]`.

## Hypothèse de cause

La page d'accueil et la conversation latérale décident chacune de leur propre entrée vers la conversation, sans règle commune sur l'accueil `[hypothèse]`.

## Critères d'acceptation

1. **Le comportement attendu est respecté**
   **Étant donné** l'accueil d'un espace dont la conversation éphémère est disponible
   **Quand** l'utilisateur l'ouvre
   **Alors** un seul bouton ouvre la conversation `[hypothèse]`
2. **Des tests couvrent la condition trouvée et corrigée**
   **Étant donné** la suite de tests
   **Quand** elle s'exécute
   **Alors** un test qui échoue avant la correction et passe après compte les entrées vers la conversation sur l'accueil dans chaque mode (éphémère, durable, indisponible), et un test couvre une page autre que l'accueil
3. **Ou : aucun changement n'est nécessaire, preuve à l'appui**
   **Étant donné** la reproduction
   **Quand** elle est exécutée sur le code actuel
   **Alors** l'accueil n'a déjà qu'une entrée vers la conversation dans chaque mode, ou le design autorise les deux, avec la preuve consignée dans une décision ; ce critère remplace 1 et 2

## Références

- design#d7 — « Principes de design », « Un composant par chose » : pastilles, lignes et messages d'état, pas les boutons `[document]`
- sc-002 — accueil du vault
- src-014 (§ 5) — les deux boutons vus à la revue
- agf-studio-front:src/app/artifacts/vault-page.component.ts — le bouton de la page, mode éphémère `[observé]`
- agf-studio-front:src/app/conversation/side-chat.component.html — le lanceur du coin `[observé]`
