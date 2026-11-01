---
id: adr-075
type: adr
title: Servir la reprise depuis les entrées structurées avec une lecture bornée
status: superseded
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

Le back end adapte les sorties structurées de `agf-method links artefacts`, `agf-method entries list <key>` et `agf-method links resolve <key>#<question>` ; le front ne parse pas les entrées Markdown. Il énumère d’abord tous les artefacts typés, vérifie le plafond de 500 clés totales, puis lit seulement les types autorisés à porter des questions. La matrice est épinglée sur agf-method 0.11.0, `agf_method/entries.py`, constante QUESTION_TYPES ; la permission de `entries list` (union décisions/questions) n’est pas une preuve d’éligibilité aux questions.

| Types installés | Questions | Traitement |
|---|---|---|
| architecture, bug, capability, design, experience, feature, journey, kpi, opportunity, prd, screen, spike, story | oui | Une lecture entries list par clé éligible |
| requirement, product-glossary | non, décisions seulement | Exclus avant programmation des lectures de questions |
| adr, source | non, aucune entrée | Exclus avant programmation des lectures de questions |

L’adapter du back end doit vérifier à son initialisation la version 0.11.0 et l’égalité des ensembles de types installés avec cette matrice et QUESTION_TYPES du package réellement invoqué. Aucun indicateur CLI inexistant n’est supposé ; le contrôle d’intégration lit les définitions du package installé. Une autre version, un type inconnu/personnalisé, une définition absente ou un décalage du registre rend la reprise indisponible jusqu’à adaptation explicite. Aucun échec de commande n’est transformé en exclusion. Une clé valide existante d’un type connu sans questions donne `question-not-found` au point de résolution, sans appel entries list/resolve ; la forme invalide reste 400 et l’artefact absent reste 404.

La sélection ne retient que `questions` de `state: open`, `location: artefact` et `malformed: false`. L’ordre et la déduplication sont ceux de req-082. `Responsable` est une chaîne de rôle libre et ne donne aucun statut personnel « attend votre réponse ». Une erreur de lecture éligible, une entrée courante malformée ou une donnée de tri invalide rend la sélection indisponible, jamais partielle.

La résolution au clic lit de nouveau l’entrée, la localise et expose texte, date, état, champs de réponse/déplacement et emplacement courant ou historique. Une révision historique corrigée n’écrase pas l’entrée canonique : utiliser le fichier et la ligne retournés par `links resolve`, puis la question correspondante de `entries list`. Une incohérence entre ces deux lectures est une indisponibilité réessayable ; aucun ancien texte n’est inventé. Aucun chemin fourni par le client n’est ouvert.

Le propriétaire est l’adapter processus du back end. Il doit introduire **AgfMethodProcessLimiter**, instance unique par processus serveur, commune à tous les vaults et à chaque lancement CLI de la méthode : lectures nouvelles, lectures de liens entrants, repositories et tout autre appel direct ou historique aux scripts de la méthode. Les opérations de fichiers/JGit sans processus CLI ne consomment pas ce quota. Les executors existants de liste/aperçu, historique, liens et journal gardent leur rôle de planification ; ils ne constituent pas ce limiteur et aucun pool supplémentaire ne contourne sa limite.

Le limiteur possède quatre places de processus actifs et une file FIFO de seize demandes de lancement au plus, toutes routes confondues. Une file pleine refuse immédiatement la demande avec l’erreur d’indisponibilité de l’opération (503 pour la reprise). Une agrégation soumet au plus quatre lectures non terminées à la fois. Un coordinateur ne détient jamais de place de processus ni de worker d’exécution CLI pendant qu’il attend des enfants ; seules les tâches feuilles qui lancent et récoltent un enfant occupent ces ressources. La coordination et l’attente des clients se font hors de ces quatre workers.

Une table de mutualisation, hors du pool feuille, admet au plus huit agrégations de vaults distincts, sans file de coordinateurs supplémentaire. Les requêtes d’un même vault rejoignent l’agrégation déjà admise, au plus seize clients par agrégation, requête initiale comprise ; les demandes excédentaires reçoivent 503. Elles partagent le résultat et l’échéance initiale, jamais une nouvelle fenêtre de dix secondes. Une fin d’agrégation retire immédiatement cette entrée ; pas de cache entre agrégations. Une résolution au clic reste fraîche et utilise le même limiteur.

Chaque opération de reprise reçoit une échéance monotone absolue à son arrivée HTTP : dix secondes, admission, attente, inventaire, lectures et nettoyage compris. Aucun timeout de sous-appel ne remet ce compteur à zéro. À neuf secondes et demie au plus, ou dès erreur/annulation, retirer les demandes non lancées et terminer les enfants concernés ; réserver le reste à leur terminaison forcée et à leur récolte. Le dernier client qui se déconnecte annule l’agrégat ; un seul client qui part ne l’annule pas pour les autres. Une place n’est libérée qu’après terminaison et récolte confirmées. Si le système ne permet pas la récolte avant l’échéance, répondre indisponible, conserver la place en quarantaine jusqu’à récolte et refuser les lancements au-delà du plafond ; ne jamais déclarer un enfant encore vivant « nettoyé ». Ces cas doivent être observables dans les vérifications de saturation, sans trace de contenu sensible.

L’absence d’invitations n’empêche pas les comptes existants. Chaque appel de script garde le plafond d’adr-043 et les arguments validés selon adr-074. L’exception HTTP locale proposée est adr-076 ; elle ne vaut pas acceptation pour un profil partagé.

## Pourquoi

[observé] `entries list cap-administration` expose q5 ouverte dans l’artefact et q4 répondue dans l’historique ; `links resolve cap-administration#q4` donne son fichier historique et sa ligne. `links overview` manque des questions non bloquantes et dates nécessaires. Le coût est une liste de toutes les clés puis N lectures éligibles, N inférieur ou égal au nombre total de clés (500 maximum) ; au clic, une recherche typée de l’artefact puis deux lectures pour un type éligible. Aucun endpoint de lot inexistant n’est supposé. [document] La revue 17 mesure 174 lectures éligibles en 5,418 s sans échec, hors inventaire et HTTP ; cela ne prouve ni le délai complet ni la tenue en contention. Le backend intégré 00ede80 possède des executors séparés et non le limiteur partagé requis ici. La stratégie complète ou indisponible évite les suggestions trompeuses sur un vault trop gros ou trop lent.

## Depuis

2026-10-29

## Décidé par

Architecte, proposition sur délégation du product owner ; acceptation après revue indépendante.
