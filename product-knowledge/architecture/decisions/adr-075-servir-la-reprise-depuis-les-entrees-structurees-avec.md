---
id: adr-075
type: adr
title: Servir la reprise depuis les entrées structurées avec une lecture bornée
status: proposed
template_version: 1
kind: decision
supersedes: null
---

# adr-075 · Servir la reprise depuis les entrées structurées avec une lecture bornée

## Porte sur

cap-consultation, req-082, vault-overview, artifact, ftr-013

## Empêche

Un front qui interprète le Markdown autrement que la méthode, une liste de trois questions incomplète présentée comme exhaustive, ou une ancienne invitation qui ne retrouve pas une question archivée.

## Règle

Le back end adapte les sorties structurées de `agf-method links artefacts`, `agf-method entries list <key>` et `agf-method links resolve <key>#<question>` ; le front ne parse pas les entrées Markdown. La sélection ne retient que `questions` de `state: open`, `location: artefact` et `malformed: false`. L’ordre et la déduplication sont ceux de req-082. `Responsable` est une chaîne de rôle libre et ne donne aucun statut personnel « attend votre réponse ».

La résolution au clic lit de nouveau l’entrée, la localise et expose texte, date, état, champs de réponse/déplacement et emplacement courant ou historique. Une révision historique corrigée n’écrase pas l’entrée canonique : utiliser le fichier et la ligne retournés par `links resolve`, puis la question correspondante de `entries list`. Une incohérence entre ces deux lectures est une indisponibilité réessayable ; aucun ancien texte n’est inventé. Aucun chemin fourni par le client n’est ouvert.

Une agrégation s’exécute une seule fois par vault à la fois, dans le pool borné existant. Le contrat de ftr-013 fixe budget total, nombre maximal de clés, concurrence, fraîcheur et erreurs. Une limite atteinte, une entrée malformée ou une lecture échouée ne devient pas une sélection partielle. L’agrégat est isolé par vault et son absence n’empêche pas les comptes existants. Chaque appel de script respecte adr-043 ; la validation de clés proposée dans adr-074 s’applique à toutes ces lectures. Aucun processus supplémentaire n’échappe au pool global.

## Pourquoi

[observé] `entries list cap-administration` expose q5 ouverte dans l’artefact et q4 répondue dans l’historique ; `links resolve cap-administration#q4` donne son fichier historique et sa ligne. `links overview` ne fournit que les questions bloquantes, sans les dates requises pour le tri. [observé] Le lecteur courant exclut les historiques de la liste d’artefacts. Le coût est donc une liste puis une lecture par clé, et deux lectures bornées à la résolution ; aucun endpoint de lot inexistant n’est supposé. La stratégie complète ou indisponible garde un résultat honnête au prix d’une absence de suggestion sur un vault trop gros ou trop lent. Les conventions HTTP restent celles du produit ; les écarts hérités des identifiants fonctionnels et du délai HTTP sont explicités pour revue dans ftr-013, sans modifier ARCHITECTURE.md.

## Depuis

2026-10-29

## Décidé par

Architecte, proposition sur délégation du product owner ; acceptation après revue indépendante.
