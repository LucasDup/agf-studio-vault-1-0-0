---
id: sty-062
type: story
title: "Le back end sert le journal des décisions d'un vault"
status: draft
template_version: 4
requirements: [req-026]
depends_on: [sty-059]
role: builder
repositories: [agf-studio-back]
---

# sty-062 · Le back end sert le journal des décisions d'un vault

## Description

La route du journal renvoie les décisions et les questions encore dans les artefacts et celles de l'historique, de la plus récente à la plus ancienne (`req-026`) ; les cas limites de date, de rôle et d'origine sont dans `sty-063`.

## Critères d'acceptation

- `req-026#ac1 « Une décision remplacée »`
  Partie livrée : les champs de la ligne dans la réponse ; l'affichage est dans `sty-064`.
- `req-026#ac2 « Du plus récent au plus ancien »`
- `req-026#ac3 « Une question qui a reçu une réponse »`
- `req-026#ac5 « Une entrée encore dans son artefact »`
- `req-026#ac6 « Une question abandonnée ou déplacée »`
- `req-026#ac12 « Deux entrées de même ID dans un même artefact »`

1. **La lecture qui liste toutes les entrées est provisoire et nommée telle** (`sty-062#c1`)
   **Étant donné** qu'aucun script d'agf-method ne liste toutes les entrées d'un vault
   **Quand** la lecture du journal est livrée
   **Alors** le code nomme cette lecture « provisoire » au sens d'`adr-018`
   **Et** la lacune est notée dans une question ouverte de la story, à remonter à agf-method

## Limites

- À ne pas modifier : les routes `artifact-history` et `artifact-diff`.
- Hors périmètre : le filtre, la recherche et l'écriture d'une entrée.

## Références

- contrat `decision-log` (`decision-log.yaml`) — route de lecture du journal des décisions d'un vault
- `adr-018` — le vault se lit par les scripts d'agf-method
- `adr-034` — lecture du journal
- `adr-043` — délais
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/` — les routes de lecture existantes

## Questions ouvertes

- **q1** · 2026-10-22 · open · Aucun script d'agf-method ne liste toutes les entrées d'un vault : la lecture du journal est provisoire (adr-018). La lacune est à remonter à agf-method.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
