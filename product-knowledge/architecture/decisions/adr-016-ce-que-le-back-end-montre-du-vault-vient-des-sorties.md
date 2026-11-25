---
id: adr-016
type: adr
title: "Ce que le back end montre du vault vient des sorties de la méthode : un lien est un champ de lien typé, les entrées se lisent par entries list, datées par leur propre date, complètes ou indisponibles"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-01
decided_by: "Architect, sur délégation du product owner d'agf-studio ; acceptation après revue indépendante."
review_before: null
---

# adr-016 · Ce que le back end montre du vault vient des sorties de la méthode : un lien est un champ de lien typé, les entrées se lisent par entries list, datées par leur propre date, complètes ou indisponibles

## Porte sur

cap-consultation, cap-navigation, cap-historique, req-082

## Empêche

Une liste de statuts ou de types écrite en dur, deux couleurs pour le même statut, un lien sortant sans lien entrant en face, un journal trié par une date que le requirement ne donne pas, une liste de questions incomplète présentée comme exhaustive, et un second lecteur du format du vault en Java qui diverge de la méthode.

## Règle

**Types, statuts, liens.**
- Les statuts, les transitions et les champs de lien d'un type se lisent par `agf-method resolve --artefact <type>`, jamais en dur ; le résultat est fixe par type.
- Le back end envoie un type, un statut, une famille et des liens typés. La famille de pastille est calculée par le back end d'après la table du design (design#cp1), la même pour tous les types ; un statut hors de la table est envoyé sans famille et le front le montre en famille neutre.
- Les cinq documents vivants ont pour clé leur nom de type (prd, architecture, design, experience, product-glossary).

**Liens.**
- Un lien est un champ de lien typé du frontmatter. Une citation `id#dN` ou une mention d'ID dans un corps n'est pas un lien et ne s'affiche pas comme tel.
- Les liens sortants se lisent dans les champs que `resolve --artefact <type>` nomme, les liens entrants par `agf-method links incoming`, dont les entrées de champ `body` (citation dans un corps) sont écartées ; le graphe local se calcule par artefact. Un lien vers un ID absent est un nœud introuvable.

**Entrées (journal des décisions, questions).**
- Le back end lit les entrées par `agf-method entries list <clé>` et n'analyse jamais lui-même le Markdown des entrées ni les fichiers de `product-delivery/history/` ; le front ne les analyse pas non plus. Les clés viennent de `links artefacts`, et seuls les types que `DECISION_TYPES` du package de la méthode nomme sont lus pour le journal (décisions et questions), `QUESTION_TYPES` pour la sélection de questions.
- Le journal couvre les entrées restées dans les artefacts et celles de `product-delivery/history/` (req-026). La date affichée et triée est la date écrite dans l'entrée ; la date du commit git qui a ajouté le bloc à l'historique est une colonne en plus quand elle est connue. Une entrée est identifiée par (fichier, origine, raison, position), jamais par son seul ID.
- Une lecture est complète ou indisponible : une erreur de lecture (échec de commande, délai) rend le journal indisponible, jamais vide ni partiel, et un échec de commande n'est jamais traduit en exclusion. Une entrée sans date, sans rôle ou dont l'artefact d'origine a disparu reste dans le journal, signalée comme le disent req-026#ac10 et req-026#ac11 ; pour la sélection de questions de la reprise, une entrée courante malformée ou une donnée de tri invalide rend la sélection indisponible, jamais partielle.

**Questions de la reprise.**
- Le back end connaît les types qui portent des questions (treize), ceux qui portent seulement des décisions (requirement, product-glossary) et ceux qui ne portent aucune entrée (adr, source). Avant de servir la reprise d'un vault, il lit `QUESTION_TYPES` et `DECISION_TYPES` du package de la méthode réellement invoqué et la version de la méthode, et les compare à ces ensembles : une version que le back end ne prend pas en charge, un type inconnu ou personnalisé, une définition absente ou une différence entre les ensembles rend la reprise indisponible jusqu'à adaptation explicite du back end. Aucun indicateur de la ligne de commande inexistant n'est supposé. Un `entries list` n'est pas une preuve qu'un type porte des questions : il unit décisions et questions.
- La sélection ne retient que les questions `state: open`, `location: artefact` et `malformed: false` ; l'ordre et la déduplication sont ceux de req-082. `Responsable` est une chaîne de rôle libre : elle ne donne aucun statut personnel « attend votre réponse ».
- La résolution d'une question lit de nouveau l'entrée : `links resolve <clé>#<question>` donne le fichier et la ligne, puis la question correspondante de `entries list` donne texte, date, état, champs de réponse ou de déplacement et emplacement courant ou historique. Une révision historique corrigée n'écrase pas l'entrée canonique. Une incohérence entre ces deux lectures est une indisponibilité réessayable, aucun ancien texte n'est inventé, et aucun chemin fourni par le client n'est ouvert.
- Une clé valide existante d'un type sans questions donne `question-not-found`, sans appel à la méthode ; une forme invalide reste `400` et un artefact absent `404`.

## Pourquoi

Les liens sont des champs de lien, écrits du côté qui dépend (agf-method/help/artefacts.md) `[document]` ; la table des familles est du design (product-knowledge/DESIGN.md) `[document]`, elle-même une `[hypothèse]` contre une règle du design system (design#q10), et n'est pas répétée ici ; aucun script ne donne la famille (gap pour agf-method). La date de l'entrée, non celle du commit, est celle de req-026#ac1 et ac2. `agf-method entries list cap-historique` donne aujourd'hui, avec la méthode 0.12.0, les entrées restées dans l'artefact et celles de l'historique, chacune avec fichier, ligne, origine, raison et date `[observé]` : la lecture directe des fichiers pour le journal, tenue pour provisoire, doit donc passer par `entries list` (écart à consigner dans ARCHITECTURE.md). Les types de questions viennent de la méthode car `entries list` ne dit pas lesquels en portent `[observé]`. Écarté : un second lecteur du format en Java, un journal trié par la date du commit, une liste partielle présentée comme complète.
