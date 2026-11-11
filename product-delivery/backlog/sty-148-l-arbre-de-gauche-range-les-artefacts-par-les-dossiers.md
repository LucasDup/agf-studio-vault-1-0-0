---
id: sty-148
type: story
title: "L'arbre de gauche range les artefacts par les dossiers du chemin renvoyé par la liste"
status: draft
template_version: 4
requirements: [req-109, req-110]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-148 · L'arbre de gauche range les artefacts par les dossiers du chemin renvoyé par la liste

## Description

L'arbre de gauche et la recherche écrivent les dossiers tels que la liste les renvoie : l'arbre imbrique les artefacts par les dossiers du chemin, avec le titre sur chaque ligne et l'ordre alphabétique à chaque niveau, et la recherche regroupe ses résultats sous le dossier racine tel qu'il est écrit, sans les trois règles d'affichage propres à agf-studio (req-109, req-110).

## Critères d'acceptation

- `req-109#ac1` « Les sections »
- `req-109#ac2` « Replier puis déplier une section »
- `req-109#ac3` « Ranger les artefacts par dossier du chemin »
- `req-109#ac4` « Distinguer attente, erreur et absence »
  Comportement repris de req-076#ac4, déjà livré ; cité pour que req-109 puisse devenir `active`.
- `req-109#ac5` « Placer les accès dans leur contexte »
  Comportement repris de req-076#ac5, déjà livré ; cité pour la même raison.
- `req-109#ac6` « Ranger les dossiers par ordre alphabétique à chaque niveau »
- `req-109#ac7` « Écrire le titre sur la ligne de chaque artefact »
- `req-110#ac1` « Trouver par fragment de titre »
- `req-110#ac2` « Trouver par fragment d'ID »
- `req-110#ac3` « Ne pas rechercher dans le corps »
  Comportement repris de req-077#ac3, déjà livré ; cité pour que req-110 puisse devenir `active`.
- `req-110#ac4` « Aucun résultat »
  Comportement repris de req-077#ac4, déjà livré ; cité pour la même raison.
- `req-110#ac5` « Recherche avec le panneau central masqué »
  Comportement repris de req-077#ac5, déjà livré ; cité pour la même raison.
- `req-110#ac6` « Normaliser et guider la saisie »
  Comportement repris de req-077#ac6, déjà livré ; cité pour la même raison.
- `req-110#ac7` « Classer les résultats »
- `req-110#ac8` « Attendre et réessayer »
  Comportement repris de req-077#ac8, déjà livré ; cité pour la même raison.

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
5. **Une ligne sans titre écrit sa clé** (`sty-148#c5`)
   **Étant donné** un artefact que la liste renvoie avec un titre vide
   **Quand** l'arbre s'affiche
   **Alors** sa ligne écrit sa clé
   **Et** aucun titre n'est deviné depuis le nom du fichier

## Limites

- À ne pas modifier : l'ouverture d'une ligne de l'arbre, identique pour toutes ; la section Méthode et ses trois entrées ; la page d'un artefact, ses onglets et ses liens ; le contrat de la liste et le champ `family`.
- À ne pas modifier : le classement des résultats à l'intérieur d'un groupe de la recherche, ni les autres comportements de la recherche.

## Références

- sc-017 — la coque et l'arbre ; `sc-017#st20` (titre d'une feature illisible) ne s'applique plus avec `req-108#d3`
- sc-003 — la liste des artefacts
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- `agf-studio-front:src/app/workspace/navigation.ts` — les trois règles d'affichage (racines, document vivant, titre d'une feature) et le rangement par dossiers
- `agf-studio-front:src/app/artifacts/artifact-list.model.ts` — les champs de la liste, dont `sourcePath`
- sty-147 — le back end sert la liste à partir de `agf-method links artefacts` ; aucune dépendance : le contrat ne change pas

## Décisions

- **d1** · 2026-11-11 · [déclaré] La ligne d'un artefact dans l'arbre porte son titre, pour tous les artefacts (product owner d'agf-studio, 2026-11-11, option « Its title, for every artefact ») : le titre que la liste de la méthode renvoie, sans libellé par nom de fichier pour les documents vivants.
  - Raison : Réponse du product owner à sty-148#q1.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-11 · [déclaré] La recherche regroupe ses résultats sous le dossier racine tel qu'il est écrit (product owner d'agf-studio, 2026-11-11, option « Root folder as written ») : mêmes groupes qu'aujourd'hui sous les noms de dossier écrits, groupes en ordre alphabétique, classement à l'intérieur d'un groupe inchangé.
  - Raison : Réponse du product owner à sty-148#q2.
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-11-11 · [déclaré] L'arbre range ses dossiers par ordre alphabétique de leur nom tel qu'il est écrit, à chaque niveau (product owner d'agf-studio, 2026-11-11, option « Alphabetical, every level ») : avec la collation française actuelle, dossiers racine compris, donc `product-delivery` précède `product-knowledge`, après Méthode. Les lignes d'artefact d'un dossier gardent l'ordre actuel (nom de fichier du chemin, puis clé) et restent placées avant les sous-dossiers.
  - Raison : Réponse du product owner à sty-148#q3.
  - Décidé par : product owner d'agf-studio

## Questions ouvertes
