---
id: sty-147
type: story
title: "La liste des artefacts du back end vient de agf-method links artefacts"
status: draft
template_version: 4
requirements: [req-015, req-019, req-028]
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-147 · La liste des artefacts du back end vient de agf-method links artefacts

## Description

Le back end sert la liste des artefacts d'un vault à partir de la commande `agf-method links artefacts`, lancée par le limiteur de processus, au lieu de parcourir lui-même les dossiers du vault et d'y lire les frontmatters, sans changer le contrat de la liste (req-015, req-019, req-028).

## Critères d'acceptation

- `req-015#ac1` « Chaque artefact est listé »
- `req-015#ac2` « Un document vivant sans ID est listé »
- `req-015#ac3` « Un vault sans artefact »
- `req-015#ac4` « Deux artefacts du même type »
- `req-019#ac1` « Dans la liste »
- `req-028#ac5` « La lecture de la liste échoue ou dépasse le délai »
  La commande qui échoue ou qui dépasse le délai compte comme une lecture de la liste qui échoue.

1. **La liste est celle de la commande** (`sty-147#c1`)
   **Étant donné** un vault dont la commande `agf-method links artefacts` renvoie 3 artefacts
   **Quand** `GET /api/v1/vaults/{vault}/artifacts` est appelé
   **Alors** la réponse contient 3 éléments, un par artefact renvoyé, sans autre filtre que ceux de la requête ni ajout propre au back end
   **Et** la commande a été lancée une fois pour cet appel, pour ce vault, par le limiteur de processus des commandes `agf-method`
2. **Le contrat de la liste ne change pas** (`sty-147#c2`)
   **Étant donné** un artefact renvoyé par la commande avec son `key`, son `type`, son `title`, son `status` et son `path`
   **Quand** la liste est servie
   **Alors** l'élément porte `key`, `type`, `title`, `status`, `family` et `sourcePath`, les mêmes champs et les mêmes noms que le contrat `artifact-list`
   **Et** `sourcePath` est le `path` renvoyé par la commande, sans le réécrire
3. **Le back end ne parcourt plus le vault pour la liste** (`sty-147#c3`)
   **Étant donné** une commande simulée qui renvoie un artefact dont aucun fichier n'existe dans le dossier du vault
   **Quand** la liste est demandée
   **Alors** cet artefact est dans la liste
   **Et** le back end n'ouvre aucun fichier du vault ni ne lit aucun frontmatter pour la construire

4. **Un artefact illisible est listé tel que la méthode le renvoie** (`sty-147#c4`)
   **Étant donné** un artefact que la commande renvoie avec un `error` non vide
   **Quand** la liste est demandée
   **Alors** la liste contient un élément pour cet artefact, avec la `key` que la méthode renvoie (son chemin, quand elle ne lit aucun ID), `sourcePath` égal à son chemin, `type`, `title` et `status` en chaînes vides et `family` nul
   **Et** le back end ne devine aucune de ces valeurs, ni depuis le nom du fichier ni depuis son contenu

## Limites

- À ne pas modifier : le contrat de la liste et le champ `family` ; le tri par type puis par titre et le filtre par type et par statut (req-015) ; la lecture d'un artefact, ses liens sortants et son graphe, qui gardent leur lecture actuelle ; la validation de la clé du vault avant toute lecture ; le délai et le limiteur eux-mêmes.
- À ne pas modifier : le choix des dossiers que la commande lit, qui est celui de la méthode installée.

## Références

- adr-015 — le vault se lit par la commande `agf-method`, lancée par le limiteur
- adr-016 — ce que le back end montre du vault vient des sorties de la méthode
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- sc-003 — la liste des artefacts
- contrat artifact-list (`artifact-list.yaml`, feature ftr-003) — liste des artefacts d'un vault
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/FileSystemArtifactReaderAdapter.java` — le parcours du vault et l'analyse du frontmatter à remplacer pour la liste
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/AgfMethodVaultGraphAdapter.java` — un lancement existant de `links artefacts` par le limiteur
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/ListArtifactsService.java` — le tri, le filtre et le délai de la liste

## Décisions

- **d1** · 2026-11-11 · [déclaré] Un artefact que la méthode renvoie illisible (champ `error` non vide) est listé tel que la méthode le renvoie (product owner d'agf-studio, 2026-11-11, option « As the method returns it ») : sous son chemin, sans type, sans titre ni statut, rien n'étant deviné par studio.
  - Raison : Réponse du product owner à sty-147#q1 : agf-studio n'ajoute aucune logique propre (prd#d54).
  - Décidé par : product owner d'agf-studio

## Questions ouvertes
