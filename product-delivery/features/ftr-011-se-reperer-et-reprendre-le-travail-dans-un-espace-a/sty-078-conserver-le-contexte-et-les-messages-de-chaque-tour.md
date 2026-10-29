---
id: sty-078
type: story
title: "Conserver le contexte et les messages de chaque tour"
status: draft
template_version: 4
requirements: [req-080]
depends_on: []
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-078 · Conserver le contexte et les messages de chaque tour

## Description

Faire reprendre une conversation persistée avec son contexte explicite, ses messages et ses événements, en réutilisant le moteur de session du prototype.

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

### c3 · Runtime compatible

```gherkin
Étant donné la session démarre avec la méthode 0.11
Quand elle invoque la méthode et tente une sauvegarde Git
Alors la méthode est disponible et la sauvegarde par agent est refusée selon adr-079
```

## Limites

Les critères des requirements restent entiers. Cette story ne vaut ni acceptation de la feature ni preuve de ses autres tranches. Les décisions de navigation et de reprise déjà acceptées restent applicables.

## Références

- sc-010
- adr-077
- adr-079
- ftr-011 — conversations.yaml et conversation-stream.yaml
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/SendMessageService.java — prototype à compléter

## Décisions

- **d1** · 2026-10-29 · Verdict global : bon pour la revue de spécification de mission 30. Structure correcte, tranche cohérente, critères cités ou vérifications propres décidables, références résolues et hypothèses couvertes par les choix explicites. La checklist documentaire passe ; statut draft conservé tant que la feature n'est pas acceptée.
  - Raison : [document] Sept critères et vérifications ; contexte/brouillon et reprise durable, moteur existant à compléter selon adr-077/079. Les interfaces SDK nécessaires sont vérifiées ; les tests réels restent à produire. Aucune preuve d'exécution des critères ni autorisation de démarrage ne découle de ce verdict.
  - Décidé par : reviewer
