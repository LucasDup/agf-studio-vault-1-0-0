---
id: sty-124
type: story
title: "Le back end dit quels statuts chaque groupe de l'aperçu additionne"
status: draft
template_version: 4
requirements: [req-104]
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-124 · Le back end dit quels statuts chaque groupe de l'aperçu additionne

## Description

Cette story applique l'évolution compatible de l'interface vault-overview : chaque groupe de l'aperçu (« en cours », « prévu », « en vigueur ») annonce les statuts qu'il additionne, pour que le front écrive ce que compte une tuile sans connaître le rattachement des statuts aux groupes (`prd#d54`), vers req-104.

## Critères d'acceptation

- `req-104#ac2` « Le chiffre est la somme de ce que la tuile annonce » — la part livrée est la lecture du back end : le compte d'un groupe est égal à la somme des comptes par type des statuts qu'il annonce.

1. **Chaque groupe annonce ses statuts** (`sty-124#c1`)
   **Étant donné** un vault dont les artefacts ont des statuts rangés dans les trois groupes et d'autres hors des groupes
   **Quand** le front lit l'aperçu
   **Alors** chacun des trois groupes, toujours dans le même ordre, porte la liste des statuts qu'il additionne, telle que le back end les range
   **Et** un statut hors des trois groupes n'est annoncé par aucun
2. **Le contrat reste compatible** (`sty-124#c2`)
   **Étant donné** un lecteur de l'aperçu qui ignore la nouvelle liste
   **Quand** il lit un aperçu, vide ou non
   **Alors** les champs, les comptes et l'ordre qu'il lit déjà sont inchangés
   **Et** pour un vault sans artefact, les groupes restent vides comme avant, sans liste inventée

## Limites

- À ne pas modifier : le rattachement des statuts aux groupes (`req-030`), le calcul des comptes par type et par statut, et les libellés « en cours », « prévu », « en vigueur », qui restent au front.
- À ne pas modifier : les autres opérations du contrat de l'aperçu.

## Références

- ftr-028 — interface vault-overview (`openapi.yaml`), opération `getVaultOverview`
- req-030#ac4 — les trois groupes de l'aperçu
- prd#d54 — le front ne porte aucune logique de statut
- sc-002#st11 — tuile qui écrit les statuts qu'elle additionne
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/model/OverviewGroup.java` — le rattachement des statuts aux groupes vit dans le back end, hors du contrat
- `agf-studio-back:contracts/openapi.yaml` — schéma `Overview`, groupes sans liste de statuts aujourd'hui

## Questions ouvertes

- **q1** · 2026-11-05 · open · La liste des statuts de chaque groupe de l'aperçu est un champ ajouté de façon compatible à l'interface vault-overview, que la ligne « Évolutions d'interface » de ftr-028 ne porte pas encore (elle ne porte que conversations). Faut-il ajouter cette ligne (nature compatible, confirmée avec le Developer, le UX designer, le PM et l'Architect), ou le front peut-il écrire ce que compte une tuile autrement sans connaître le rattachement des statuts aux groupes (prd#d54) ?
  - Posée par : analyste
  - Responsable : Architect
  - Bloquante : oui
