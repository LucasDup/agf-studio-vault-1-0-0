---
id: out-001
type: outcome
title: "Product owners et business analysts actifs avec un agent chaque semaine"
status: draft
template_version: 1
measurement: to-define
capabilities: []
---

# out-001 · Product owners et business analysts actifs avec un agent chaque semaine

## Changement visé

Les product owners et les business analysts travaillent leur produit avec la méthode dans agf-studio plutôt que dans VS Code, où chacun gère sa propre configuration `[déclaré]` (product owner d'agf-studio, 2026-10-20).
Ce KPI est le north star : il dit si le travail avec les agents a vraiment quitté VS Code, et il guide le choix des prochaines features.

## Contribution

Le PM écrit cette section au prochain changement de l'outcome.

## Indicateur

| Version | Formule | Population | Période | Unité | Sens d'amélioration | Source | Depuis |
|---|---|---|---|---|---|---|---|
| v1 | nombre de pseudonymes distincts, sans distinction de rôle (`out-001#d3`), qui ont eu au moins une conversation avec un agent de la méthode dans agf-studio pendant la semaine ; une semaine sans donnée de mesure n'est pas comptée à zéro mais signalée comme manquante. | les utilisateurs qui ont accès à au moins un espace ; les comptes de test sont exclus ; l'équipe d'agf-studio est comptée, son espace étant le premier ouvert (prd#d16) ; un utilisateur présent dans plusieurs espaces compte une fois. | semaine calendaire, du lundi au dimanche, fuseau Europe/Paris `[déclaré]` (product owner d'agf-studio, 2026-10-21). | nombre d'utilisateurs, entier. | hausse | les événements d'usage écrits par le UsageEventPort d'adr-018, chacun avec le pseudonyme stable de son utilisateur et sans rôle (`req-054`, `cap-mesure-usage#d3`) ; out-001 se construit à partir de ces journaux, sans route de lecture ni contrat ; la mesure n'existe pas encore. ; product owner d'agf-studio `[déclaré]` (product owner d'agf-studio, 2026-10-21) | à préciser [hypothèse] |

## Référence

| Indicateur | Valeur de départ | Date | Origine |
|---|---|---|---|
| v1 | 0 utilisateur par semaine, agf-studio n'ayant pas encore de discussion avec les agents `[observé]` (PRD, « Ce que le produit fait aujourd'hui »). | à préciser [hypothèse] | [observé] |

## Effets pervers

Le PM écrit cette section au prochain changement de l'outcome.

## Décisions

- **d1** · 2026-10-21 · La cible de out-001 est fixée : tranche locale, chaque membre de l'équipe d'agf-studio actif avec le super agent chaque semaine pendant quatre semaines consécutives, comptées à partir de la première semaine entière qui suit le passage de ftr-002 à done ; tranche partagée, un trigramme pilote actif chaque semaine, sa date fixée au démarrage de la tranche partagée. La période est confirmée : semaine calendaire, du lundi au dimanche, fuseau Europe/Paris. Le responsable des données est confirmé : le product owner d'agf-studio. [déclaré] (product owner d'agf-studio, 2026-10-21)
  - Raison : Réponse du product owner à prd#q23 : sans cible ni date, rien ne dit quand le MVP a réussi. La référence reste 0 utilisateur par semaine. Les deux étiquettes d'hypothèse de la période et du responsable des données sont retirées.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d2** · 2026-10-21 · Passage au statut active confirmé : Le résultat, le périmètre et chaque ligne de formule (calcul, population, période, unité, sens d'amélioration, source des données, responsable des données) sont renseignés et sans ambiguïté. ; La valeur de départ, la cible et la date cible sont fixées, et la valeur de départ indique son origine. ; La source des données est accessible et le responsable des données est nommé par son rôle.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d3** · 2026-11-03 · [déclaré] (product owner d'agf-studio, 2026-11-03) out-001 abandonne le rôle : le décompte hebdomadaire se fait par pseudonyme seul, sans distinction entre product owner et business analyst. Sa source est l'ensemble des événements d'usage écrits avec le pseudonyme stable de l'utilisateur par le UsageEventPort d'adr-018 (cap-mesure-usage#d3). Il n'a ni route de lecture ni contrat : il se construit à partir des journaux, c'est-à-dire des événements d'usage écrits, et il n'y a aucune API à ajouter.
  - Raison : Réponse du product owner à ftr-014#d3, points (a), (b) et (c), prise en personne le 2026-11-03. Le rôle n'a aucune source (les espaces ne connaissent que les rôles user et viewer, sty-029#d9 point c) et le product owner choisit de ne pas en créer. La formule (calcul, population, source) est reformulée en conséquence par l'analyste (exécution headless) ; le titre et le nom de fichier de out-001 gardent les mots « product owners et business analysts » faute d'un renommage décidé : ils nomment la population visée, pas une distinction du calcul.
  - Alternatives écartées : Fournir le rôle depuis une nouvelle source de rôle métier : écarté par le product owner. Ajouter une route de lecture ou un contrat pour out-001 : écarté, la lecture se fait dans les journaux.
  - Décidé par : product owner d'agf-studio
