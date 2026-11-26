---
id: sty-078
type: story
title: "Conserver le contexte et les messages de chaque tour"
status: done
template_version: 1
requirements: [req-080]
depends_on: [sty-084]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-078 · Conserver le contexte et les messages de chaque tour

## Description

Conserver pendant la vie du serveur le contexte explicite, les messages et le rejeu des événements d’une conversation locale, en réutilisant le moteur de session du prototype.

## Critères d'acceptation

- `req-080#ac1` — Consulter sans déplacer le contexte.
- `req-080#ac2` — Changer explicitement de contexte.
- `req-080#ac3` — Confirmer un changement avec brouillon.
- `req-080#ac4` — Garder le cumul de la conversation.

### c1 · Concurrence de contexte

```gherkin
Étant donné deux fenêtres sur la même version
Quand elles changent le contexte ou envoient simultanément
Alors une seule mutation réussit et le refus ne déplace ni ne perd le brouillon
```

### c2 · Reprise du flux

```gherkin
Étant donné un tour interrompu par un redémarrage et des événements déjà reçus
Quand la conversation est rouverte
Alors les messages et leurs IDs restent stables et les événements reprennent sans doublon ni perte silencieuse
```

**Différé — phase persistante uniquement.** Ce critère reste non vérifié ; il ne passe pas grâce à un test en mémoire et ne fait pas partie de la recette locale autorisée par le choix utilisateur.


### c3 · Runtime compatible

```gherkin
Étant donné la session démarre avec la méthode 0.11
Quand elle invoque la méthode et tente une sauvegarde Git
Alors la méthode est disponible et la sauvegarde par agent est refusée selon adr-020
```

### c4 · Reconnexion dans le même processus

```gherkin
Étant donné une conversation locale et un flux coupé sans redémarrage du serveur
Quand le client relit le snapshot puis reprend après son curseur
Alors les IDs et le contexte restent stables sans doublon ni perte silencieuse
Et le masquage ou la déconnexion du client ne termine pas le tour
```

## À préserver

Le tour écrit dans la branche/worktree dédiés et termine sans commit automatique selon adr-024 (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts) ; contexte et rejeu restent ceux de cette story. L’approbation indexée appartient à sty-085.

Les critères des requirements restent entiers. Cette story ne vaut ni acceptation de la feature ni preuve de ses autres tranches. Les décisions de navigation et de reprise déjà acceptées restent applicables.

## Références

- adr-009 — limite locale explicite ; c2 différé et non réussi.
- sc-010
- adr-021
- adr-020
- ftr-011 — conversations.yaml et conversation-stream.yaml
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/SendMessageService.java — prototype à compléter

## Décisions

- **d1** · 2026-10-29 · Verdict global : bon pour la revue de spécification de mission 30. Structure correcte, tranche cohérente, critères cités ou vérifications propres décidables, références résolues et hypothèses couvertes par les choix explicites. La checklist documentaire passe ; statut draft conservé tant que la feature n'est pas acceptée.
  - Raison : [document] Sept critères et vérifications ; contexte/brouillon et reprise durable, moteur existant à compléter selon adr-021/079. Les interfaces SDK nécessaires sont vérifiées ; les tests réels restent à produire. Aucune preuve d'exécution des critères ni autorisation de démarrage ne découle de ce verdict.
  - Décidé par : reviewer
- **d2** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-10-29 · Phase locale mission 44 : c2 reste textuellement conservé et différé, non testé/non réussi ; c4 vérifie la reconnexion dans le même processus. Les quatre critères req-080 et c1/c3 restent entiers. Dépendance sty-084 pour la liaison explicite. La fermeture locale ne pourra pas prétendre une reprise persistante et devra porter la dérogation de phase relue.
  - Raison : Choix utilisateur explicite sans base ; aucun nouveau verdict indépendant ni preuve SDK/fournisseur.
  - Décidé par : analyste, auteur mission 44
- **d4** · 2026-10-29 · Mission47 : fin de tour sans commit automatique. Cette tranche conserve conversation réelle, contexte et rejeu en mémoire ; l’accord exact sur l’index appartient à sty-085. c2 reste différé et non réussi, c3 garde les permissions effectives ADR079 ; ADR081 borne l’état technique CLI volatile.
  - Raison : Amendement utilisateur prioritaire ; aucun changement d’identité ou de persistance.
  - Décidé par : analyste, auteur mission 47
- **d5** · 2026-10-29 · Mission53, revue indépendante du périmètre local : Verdict global : bon. Structure et contenu corrects ; checklist de préparation satisfaite, critères finis/vérifiables et tranche bornée.
  - Raison : Huit contrôles dont c2 persistant différé/non passé ; contexte/rejeu en processus et SDK réel restent ; aucun commit automatique à la fin du tour. Revue de spécification sous délégation, pas exécution des critères ni clôture.
  - Décidé par : reviewer
- **d6** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d7** · 2026-10-31 · Vérification des critères de sty-078 sur le code de main (agf-studio-back 3a0908e, agf-studio-front 3d1e6b1) : req-080#ac1 et ac2 prouvés par side-chat.component.spec « viewing B does not change A… » et LocalChatTest.context_cas_and_no_change_turn ; ac3 par « cancelling the context confirmation keeps draft and context… » et la même spec de confirmation ; ac4 par « a confirmed context change calls only the context operation » ; c1 par LocalChatTest.context_change_racing_a_send_admits_exactly_one et refused_context_change_leaves_context_and_generation_unchanged, et côté front « a refused context change keeps the draft and says so » ; c3 par HeadlessPermissionPolicyTest (agf-git et .git refusés à la session) et RuntimeSdkBoundaryTest, la disponibilité d'agf-method 0.11 dans la session étant la preuve manuelle du 2026-10-29 (rapports 70 et 81) ; c4 par LocalChatLifecycleTest et LocalChatSseHandshakeTest et les specs de rejeu du front. Exception acceptée : c2 (reprise après redémarrage) est différé par ftr-011 (« Différé explicitement après cette version locale ») et adr-009, conservé comme critère de la phase persistante, non exécuté et non réussi ici. Revues indépendantes : rapports 03a et 03b du 2026-10-31.
  - Raison : Rapports 02, 04, 05, 03a et 03b de .pi/COORDINATION/agf-studio-dev-20261031 ; suites : back 536 tests sans échec, front 320.
  - Décidé par : coordinateur (mandat du product owner, 2026-10-31)
- **d8** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par coordinateur (mandat du product owner, 2026-10-31)
  - Décidé par : coordinateur (mandat du product owner, 2026-10-31)
