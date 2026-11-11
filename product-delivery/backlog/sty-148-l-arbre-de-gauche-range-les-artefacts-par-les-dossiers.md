---
id: sty-148
type: story
title: "L'arbre de gauche range les artefacts par les dossiers du chemin renvoyé par la liste"
status: draft
template_version: 4
requirements: [req-076]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-148 · L'arbre de gauche range les artefacts par les dossiers du chemin renvoyé par la liste

## Description

L'arbre de gauche imbrique les artefacts par les dossiers du chemin que la liste renvoie, avec les noms de dossier tels qu'ils sont écrits, sans les trois règles d'affichage propres à agf-studio (req-076).

## Critères d'acceptation

- `req-076#ac1` « Les trois sections »
  Cette tranche livre la section Méthode et ses trois entrées, et l'accès aux artefacts du vault sous leur dossier racine ; les noms « Product Knowledge » et « Product Delivery » ne s'appliquent plus (`req-076#d3`).
- `req-076#ac2` « Replier puis déplier une section »
- `req-076#ac3` « Ranger les artefacts par dossier source »
  Cette tranche livre le rangement des artefacts dans les dossiers de leur chemin, sans groupe de type ajouté, avec des dossiers non ouvrables comme artefacts, la clé et le chemin inchangés et aucun fichier technique devenu artefact ; l'ordre des racines et le libellé d'un document vivant ne s'appliquent plus (`req-076#d3`).
- `req-076#ac4` « Distinguer attente, erreur et absence »
- `req-076#ac5` « Placer les accès dans leur contexte »

1. **L'arbre suit les dossiers du chemin** (`sty-148#c1`)
   **Étant donné** un artefact dont la liste renvoie le chemin `product-knowledge/capabilities/cap-consultation/req-015-lister-les-artefacts-d-un-vault-par-type-titre-et-statut.md`
   **Quand** l'arbre s'affiche
   **Alors** l'artefact est dans le dossier `cap-consultation`, lui-même dans `capabilities`, lui-même dans `product-knowledge`, chaque nom de dossier écrit comme dans le chemin
   **Et** deux artefacts de chemins qui partagent un dossier sont dans le même dossier de l'arbre
2. **Aucune règle d'affichage propre au front** (`sty-148#c2`)
   **Étant donné** la liste d'un espace qui contient les deux dossiers racine du vault, un document vivant et une feature sous `product-delivery/features/`
   **Quand** l'arbre s'affiche
   **Alors** les dossiers racine sont écrits `product-knowledge` et `product-delivery`, et aucun groupe « Autres artefacts » n'existe
   **Et** le dossier d'une feature est écrit par son nom de dossier seul, sans le titre de la feature
   **Et** le document vivant est rangé dans le dossier de son chemin comme tout autre artefact
3. **Un chemin hors des deux dossiers racine** (`sty-148#c3`)
   **Étant donné** un artefact dont le chemin renvoyé commence par un autre dossier
   **Quand** l'arbre s'affiche
   **Alors** il est sous ce dossier, écrit comme dans le chemin, et non dans un groupe de remplacement
4. **L'arbre ne lit que la liste** (`sty-148#c4`)
   **Étant donné** la liste d'un espace
   **Quand** l'arbre s'affiche
   **Alors** les dossiers et les artefacts viennent du seul `sourcePath` de chaque élément de la liste
   **Et** aucun appel supplémentaire n'est fait pour un titre ou un nom

## Limites

- À ne pas modifier : l'ouverture d'une ligne de l'arbre, identique pour toutes ; la section Méthode et ses trois entrées ; la page d'un artefact, ses onglets et ses liens ; le contrat de la liste et le champ `family`.
- À ne pas modifier : la recherche, hors de ce que la question `q2` demande.
- Sans réponse à `q1` et `q3`, le libellé d'une ligne d'artefact et l'ordre des dossiers restent ceux de l'arbre actuel.

## Références

- sc-017 — la coque et l'arbre ; `sc-017#st20` (titre d'une feature illisible) ne s'applique plus avec `req-108#d2`
- sc-003 — la liste des artefacts
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- `agf-studio-front:src/app/workspace/navigation.ts` — les trois règles d'affichage (racines, document vivant, titre d'une feature) et le rangement par dossiers
- `agf-studio-front:src/app/artifacts/artifact-list.model.ts` — les champs de la liste, dont `sourcePath`
- sty-147 — le back end sert la liste à partir de `agf-method links artefacts` ; aucune dépendance : le contrat ne change pas

## Questions ouvertes

- **q1** · 2026-11-11 · open · Que porte la ligne d'un artefact dans l'arbre, maintenant que le libellé d'un document vivant par son nom de fichier ne s'applique plus : son titre pour tous, ou le nom de son fichier pour tous ? Le masquage de la clé quand elle est identique au libellé suit la réponse.
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : oui
- **q2** · 2026-11-11 · open · Comment la recherche regroupe-t-elle et ordonne-t-elle ses résultats une fois les noms « Product Knowledge » et « Product Delivery » retirés (req-077#ac1, ac2 et ac7 les nomment) : par dossier racine tel qu'écrit, et dans quel ordre des groupes ?
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : oui
- **q3** · 2026-11-11 · open · Dans quel ordre l'arbre range-t-il les dossiers racine, les dossiers et les artefacts d'un dossier, maintenant que l'ordre « Product Knowledge puis Product Delivery » ne s'applique plus : l'ordre de la liste de la méthode, l'ordre alphabétique des noms écrits, ou l'ordre actuel de l'arbre ?
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : oui
