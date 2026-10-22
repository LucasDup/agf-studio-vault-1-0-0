---
id: src-001
type: source
title: "Cadrage d'agf-studio"
status: active
template_version: 1
origin: document
dated: 2026-10-20
from: "inbox/cadrage-agf-studio-2026-10-20.md"
sha256: "5ffe24be0ed04e7fe68e057fcfe934a5759ebae63f81ef29da91dda8e072dc50"
author: "responsable produit, Agentic Factory"
replaces: null
---

# src-001 · Cadrage d'agf-studio

## Résumé

### Ce que dit le document

- à préciser

### Pistes

- à préciser

### Questions ouvertes

- à préciser

## Texte promu

```text
# Cadrage d'agf-studio · notes du product owner · 2026-10-20

Document source déposé dans l'inbox par le coordinateur, le 2026-10-20.
Il contient la transcription vocale du product owner d'agf-studio (responsable de l'Agentic Factory, organisation : la même que les auteurs de la méthode), nettoyée des seules erreurs de transcription évidentes, puis les décisions prises dans la discussion de cadrage qui a suivi.
C'est une preuve `[déclaré]` : les agents la citent, ils ne la modifient pas.

## 1. Transcription vocale (product owner d'agf-studio, 2026-10-20)

Voici la tête de l'application que je veux ici, avec les objectifs.
Il faut challenger un peu ce qui avait été donné initialement, parce que le vault que vous avez commencé à construire (ce qui a été fait à partir de BMAD) est quelque chose qu'un de mes collègues a fait.
C'était vraiment une surcouche par rapport à BMAD, par rapport à ses artefacts, et c'était pensé autour de la gouvernance et du fait qu'un auditeur pouvait revoir le travail après coup.

Moi, je me détache un peu de tout ça ; j'ai autre chose en tête, donc il faut prendre mon approche plutôt que la sienne.
Ce qu'il faut conserver : il a passé beaucoup de temps à développer un produit qui fonctionne ; il y a déjà un début d'API [transcription incertaine], des choses qui tournent.
Il ne faut pas tout mettre à la poubelle, mais c'est plus une référence qu'un produit à proprement parler.

Ce que je veux : regardez la manière dont l'Agentic Factory fonctionne.
Il y a plusieurs repositories à l'intérieur, mais celui qui est intéressant en particulier, c'est agf-method.
agf-method est un fork de BMAD qui permet de définir un certain nombre d'artefacts, de type product knowledge ou product delivery.
Regardez à quoi ressemblent ces artefacts, regardez leur cycle de vie.

Ce qu'on cherche à faire, c'est une application à destination des product owners et des business analysts pour qu'ils puissent très facilement interagir avec ces artefacts.
Je veux la possibilité de visualiser ce markdown, mais dans un outil très user friendly.

- Quand on ouvre une page, le frontmatter doit être rendu avec des petits tags, des pastilles, quelque chose de plus sympa que du YAML au sommet, avec un code couleur pour montrer si c'est actif, encore en cours, ce genre de choses.
- Il faut pouvoir voir tous les artefacts reliés, avec un petit graphe sur le côté.
- De manière générale, plus pour le plaisir qu'autre chose, il faudrait pouvoir voir le graphe global de tous les artefacts.
- Idéalement, pouvoir discuter avec le super agent sur le côté, pour interagir directement avec ces artefacts.
- Pouvoir regarder la différence et voir l'historique d'un artefact au fil du temps en utilisant l'historique git, voir ce qui a été modifié avec une sorte de diff en ligne ; pas trop technique, mais quelque chose qui se voit.
- Autre point très important : on a la possibilité de lier des repositories ; il faudrait un affichage qui montre les repositories qui ont été liés.

L'idée est de construire cette surcouche pour product owners et business analysts, qu'ils s'y connectent pour voir la connaissance du produit, ce qui est en cours, ce qui est prévu.
Il faut rendre l'expérience fluide et la plus agréable possible.

## 2. Décisions de la discussion de cadrage (product owner d'agf-studio, 2026-10-20)

1. **Où vit le pivot.** Le même vault et le même produit : le PRD est réécrit, une décision enregistre la réorientation ; l'ancien brief et l'ancien PRD BMAD restent cités comme documents d'origine du code ; cette note est la nouvelle source.
2. **Nom du produit.** `agf-studio`, choisi après un brainstorming de noms (directions explorées : la lecture d'un corpus, la trame des liens, l'orientation, la lumière sur le vault ; `agf-trame` et `agf-atlas` étaient les autres finalistes). La forme `agf-<mot>` suit les repositories de la factory (agf-method, agf-builder, agf-tester, agf-orchestrator).
3. **Gouvernance.** Conservée mais simplifiée au départ : voir qui a modifié un artefact et quand, par l'historique git, et une visualisation propre du journal des décisions (les entrées de `product-delivery/history/`). La chaîne de preuve de BMAD-IHM (journal WORM, export forensique, validation à quatre yeux, demandes de modification) n'est plus la direction du produit. Si la façon dont la méthode construit l'historique se prête mal à cette visualisation, un gap est ouvert dans l'inbox de l'umbrella, pas contourné dans le produit.
4. **Travail de delivery en cours.** Remise à plat complète : les features ftr-001 à ftr-004 et leurs stories sont abandonnées (`dropped`), les requirements qu'elles portaient sont retirés (`retired`), les opportunities de l'ancienne direction sont abandonnées ; rien n'est supprimé, la méthode ne supprime jamais un fichier.
5. **Socle technique.** Léger : Angular et Spring Boot sont conservés pour l'instant ; le reste de la pile héritée (base PostgreSQL, Vault, copie WORM S3, annuaire) n'est gardé que si le périmètre d'agf-studio en a besoin ; c'est à l'Architect de le dire et de l'enregistrer en décision.
6. **Lecture d'un vault.** Par les scripts d'agf-method quand ils existent (`links.py` pour les liens inverses et l'aperçu, `resolve.py`, `vault_git.py`, `catalogue.py`), l'analyse du frontmatter ne servant qu'au rendu ; une lacune des scripts est remontée comme feedback à agf-method, pas comblée dans agf-studio. C'est la règle que la factory s'applique à elle-même (ADR 04 de l'umbrella).
7. **Discussion avec le super agent.** Dans le périmètre du PRD, hors de la première feature ; le runtime (Claude Agent SDK, Copilot SDK, proxy LiteLLM de l'entreprise) est une question ouverte pour l'Architect.
8. **Design system.** Le design system « Agentic Factory » (copie dans `inbox/design-system-agentic-factory.md`) est utilisé à titre exceptionnel, à la place du design system de l'entreprise (Propulsion) déclaré obligatoire par `ck:6-developpement-frontend-angular`. L'exception est actée par le product owner le 2026-10-20 ; elle répond à `design#q1`.
9. **`inbox/prd-suggestion.md`.** C'est un brouillon antérieur de la même vision, écrit par le même product owner pour un kit différent ; il sert de preuve `[document]` pour l'intention, ses parties propres à ce kit sont ignorées.
10. **Gates.** Le coordinateur confirme les lignes de gate « confirmée » en tant que « coordinateur » et le product owner relit ; le PRD reste `draft` tant que ses questions ouvertes ne sont pas répondues par le product owner.
```
