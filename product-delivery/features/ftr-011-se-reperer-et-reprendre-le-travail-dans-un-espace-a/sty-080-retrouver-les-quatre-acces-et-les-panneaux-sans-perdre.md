---
id: sty-080
type: story
title: "Retrouver les quatre accès et les panneaux sans perdre le travail"
status: draft
template_version: 4
requirements: [req-078, req-079]
depends_on: [sty-074, sty-075, sty-076, sty-079]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-080 · Retrouver les quatre accès et les panneaux sans perdre le travail

## Description

Composer arbre, recherche, invitation et conversation dans le même espace à onglets avec conservation des panneaux et brouillons.

## Critères d'acceptation

- `req-078#ac1` — Même ouverture depuis quatre accès.
- `req-078#ac2` — Rouvrir le panneau central.
- `req-078#ac3` — Atteindre une question.
- `req-078#ac4` — Artefact devenu introuvable.
- `req-078#ac5` — Document vivant.
- `req-079#ac1` — Retrouver les onglets et leur lecture.
- `req-079#ac2` — Retrouver la conversation et le brouillon.
- `req-079#ac3` — L'agent continue pendant le masquage.
- `req-079#ac4` — Utiliser l'espace libéré.
- `req-079#ac5` — Artefact supprimé pendant le masquage.
- `req-079#ac6` — Une section ciblée prime sur la position restaurée.
- `req-079#ac7` — Retrouver les commandes avec deux panneaux masqués.
- `req-079#ac8` — Rouvrir sans notification automatique.
- `req-079#ac9` — Rechercher pendant que seule la conversation est visible.

### c1 · Invitation puis guidage

```gherkin
Étant donné une invitation encore ouverte et un brouillon sur un autre contexte
Quand l’utilisateur ouvre la question puis choisit Travailler sur cet artefact
Alors la lecture précède toute interaction, le changement demande confirmation et le brouillon proposé reste à envoyer explicitement
```

## Limites

Les critères des requirements restent entiers. Cette story ne vaut ni acceptation de la feature ni preuve de ses autres tranches. Les décisions de navigation et de reprise déjà acceptées restent applicables.

## Références

- sc-002
- sc-010
- sc-017
- adr-077
- ftr-011

## Décisions

- **d1** · 2026-10-29 · Verdict global : faible pour la porte ready de mission 30. Structure et traçabilité correctes ; checklist de taille non satisfaite : les 14 critères cités de req-078 et req-079, plus c1, font 15 critères, au-delà des 3 à 8 prévus. La couverture complète ne suffit pas à confirmer une seule tranche de travail. Aucun critère n'est retiré et la story reste draft.
  - Raison : [document] Revue indépendante avant promotion. Le propriétaire du découpage doit résoudre le dimensionnement en préservant tous les critères et la preuve de composition des quatre accès et panneaux, puis faire recontrôler la porte. L'acceptation PM de ftr-011 reste également absente ; aucun statut ni contenu auteur n'est corrigé pour fabriquer un résultat positif.
  - Décidé par : reviewer
