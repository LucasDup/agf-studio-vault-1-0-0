---
id: sty-124
type: story
title: "Le back end dit quels statuts chaque groupe de l'aperçu additionne"
status: in-progress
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
3. **Le contrat des conversations ne déclare plus `dependency-unavailable`** (`sty-124#c3`)
   **Étant donné** le contrat des conversations du back end (`agf-studio-back:contracts/conversations-v2.json`, schéma `Capabilities`, champ `reason`)
   **Quand** cette story est livrée
   **Alors** `dependency-unavailable` n'y est plus déclarée
   **Et** le back end n'émet toujours aucune `dependency-unavailable` : `RuntimeV2Controller` renvoie `runtime-disabled` ou `activation-incomplete` (`ftr-028#d20`)

## Limites

- À ne pas modifier : le rattachement des statuts aux groupes (`req-030`), le calcul des comptes par type et par statut, et les libellés « en cours », « prévu », « en vigueur », qui restent au front.
- À ne pas modifier : les autres opérations du contrat de l'aperçu ; seule exception, le retrait de `dependency-unavailable` du contrat des conversations (`sty-124#c3`, `ftr-028#d20`).

## Références

- ftr-028 — interface vault-overview (`openapi.yaml`), opération `getVaultOverview`
- req-030#ac4 — les trois groupes de l'aperçu
- prd#d54 — le front ne porte aucune logique de statut
- sc-002#st11 — tuile qui écrit les statuts qu'elle additionne
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/model/OverviewGroup.java` — le rattachement des statuts aux groupes vit dans le back end, hors du contrat
- `agf-studio-back:contracts/openapi.yaml` — schéma `Overview`, groupes sans liste de statuts aujourd'hui
- ftr-028#d20 — `dependency-unavailable` retirée de l'énumération de `Capabilities.reason`, jamais émise par le back end

## Décisions

- **d1** · 2026-11-05 · [déclaré] La story est alignée sur ftr-028#d20 : le critère sty-124#c3 ajoute le retrait de `dependency-unavailable` du contrat des conversations (le back end n'en émet toujours aucune), et les Limites nomment cette exception au contrat de l'aperçu.
  - Raison : ftr-028#d20 demande à l'analyste de reprendre les stories draft ; sty-124 est la seule story du back end de la feature.
  - Décidé par : analyst
- **d2** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-028 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)

## Questions ouvertes
