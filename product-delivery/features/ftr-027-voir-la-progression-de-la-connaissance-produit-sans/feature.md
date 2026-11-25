---
id: ftr-027
type: feature
title: Voir la progression de la connaissance produit sans bloquer le travail
status: ready
template_version: 8
slice: progression-documentation
budget_days: null
opportunity: null
outcomes: []
depends_on: [ftr-002, ftr-005, ftr-015]
---

# ftr-027 · Voir la progression de la connaissance produit sans bloquer le travail

## Pourquoi

Les membres de l'espace doivent voir ce qui reste à documenter sans attendre la mise en route complète. La progression déjà spécifiée dans `req-047` peut être livrée séparément du guide, des jetons et du dépôt de documents, dont les contrats sont repris (`ftr-004`). Le coordinateur a approuvé cette séparation sans retirer ces besoins du produit [déclaré].

## Résultat attendu

Les membres lisent l'état réel de la documentation de leur espace, puis ouvrent une conversation ou une feature même quand cette documentation est incomplète.

## Solution

**Dans le périmètre**

- La progression de la connaissance produit sur l'accueil et dans la navigation, dans l'ordre de la méthode, jusqu'à « Documentation complète ».
- La distinction entre un document vivant complet et le compte des artefacts faits parmi ceux qui comptent ; les opportunities promues suivent la méthode.
- La mise à jour après une fusion, l'état indisponible et l'absence de blocage des conversations et des features.

**Exclu**

- Le guide de premier usage, les connexions, les clones de code et le dépôt de documents restent dans `ftr-004`.
- L'activation du profil runtime et la synchronisation de son clone de lecture : fondations de `ftr-015` ; calcul et affichage peuvent être construits en parallèle, mais la feature complète ne se livre pas avant la preuve de fraîcheur distante.
- Les artefacts de livraison dans le calcul de la progression.

**Contraintes et pièges**

- Le calcul suit les statuts et les données d'agf-method, jamais une seconde interprétation de ses règles.
- Un vault illisible n'est pas affiché comme une documentation vide (`req-047#ac6`).
- La progression ne modifie ni les droits d'accès existants ni les limites des conversations (`req-047#ac4`).
- La relecture distante périodique n'existe pas encore dans le back end observé ; la dépendance `ftr-015` est réelle. Un test qui ne fait que modifier le clone local ou simuler une réponse HTTP ne prouve pas `req-047#ac7`.

## Évolutions d'interface

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| `space-progress` | `space-progress.yaml` | compatible | sty-092 |

## Terminé quand

1. L'accueil et la navigation affichent les dix types de connaissance dans l'ordre de la méthode ; les documents vivants et les types comptés présentent les formes définies par `req-047#ac1`, `req-047#ac8` et `req-047#ac9`.
2. « Documentation complète » apparaît seulement quand chaque ligne est au vert ; un type absent et un artefact retiré ou abandonné suivent `req-047#ac2`, `req-047#ac3` et `req-047#ac5`.
3. Depuis une progression incomplète, une conversation peut être ouverte et la création d'une feature reste disponible (`req-047#ac4`).
4. Un vault illisible est signalé comme indisponible sans faux compte vide, et une fusion distante est visible dans les 60 s lorsque la relecture par jeton du vault est active (`req-047#ac6`, `req-047#ac7`).

## Décisions

- **d1** · 2026-11-01 · Le coordinateur approuve [déclaré] la séparation de la progression dans ftr-027 : req-047 et les stories existantes sty-039 à sty-042 changent de feature, sans abandon d'aucun critère ; le guide, les clones et les documents restent dans ftr-004. Les calculs et l'interface peuvent être construits en parallèle des fondations, mais req-047#ac7 exige une preuve réelle de relecture distante dans les 60 s avant la livraison complète.
  - Raison : Décision explicite du coordinateur pendant la préparation autonome ; la reprise de ftr-004 et la décision sur les pièces jointes ne doivent pas immobiliser la préparation indépendante de la progression.
  - Décidé par : exécution headless
- **d2** · 2026-11-01 · Verdict global : excellent — structure, valeur, périmètre et architecture solides. Revue indépendante adversarial et edge-case-hunter exécutée sur ftr-027 et req-047 : absences et exclusions, lecture impossible, répétitions/304, accès refusé ou révoqué, révision concurrente et fusion distante tracés. Le contrat propre à ftr-027 corrige le garde-fou de lancement et la validation conditionnelle avant découpage. La preuve de 60 s reste une mesure de bout en bout après livraison du clone relu, pas une simulation de réponses.
  - Raison : Décision de validation du coordinateur [déclaré] après revue et corrections autorisées. Checklist feature et requirement passent, aucun constat critique ou élevé, check ciblé sans erreur ni avertissement. Revue d'architecture : frontières agf-method/ports, lecture sans mutation, autorisation existante et dépendance ADR-023/025 conservées.
  - Décidé par : reviewer
- **d3** · 2026-11-01 · The feature checklist passes.
  - Raison : Revue indépendante consignée dans ftr-027#d2 et req-047#d3 ; acceptation de validation explicite du coordinateur, sans prétention d'approbation humaine.
  - Décidé par : reviewer
- **d4** · 2026-11-01 · Every requirement that names this feature in its `features` passes the requirement checklist.
  - Raison : Revue indépendante consignée dans ftr-027#d2 et req-047#d3 ; acceptation de validation explicite du coordinateur, sans prétention d'approbation humaine.
  - Décidé par : reviewer
- **d5** · 2026-11-01 · The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions.
  - Raison : Revue indépendante consignée dans ftr-027#d2 et req-047#d3 ; acceptation de validation explicite du coordinateur, sans prétention d'approbation humaine.
  - Décidé par : reviewer
- **d6** · 2026-11-01 · The architect has also reviewed the feature, because it touches the architecture (it changes an interface, or it or a requirement naming it cites an adr).
  - Raison : Revue indépendante consignée dans ftr-027#d2 et req-047#d3 ; acceptation de validation explicite du coordinateur, sans prétention d'approbation humaine.
  - Décidé par : reviewer
- **d7** · 2026-11-01 · Passage au statut validated confirmé : La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions. ; L'Architect a aussi relu la feature, parce qu'elle touche l'architecture (elle change une interface, ou elle ou un requirement qui la nomme cite un adr).
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d8** · 2026-11-01 · Le découpage conserve toutes les obligations : sty-092 applique le contrat, sty-039 est le traceur front/API/lecture de la méthode, sty-040 affiche la complétude, sty-041 garde les commandes ouvertes et sty-042 partage l'état relu entre accueil et navigation ; sty-093 porte seule la preuve réelle de fraîcheur distante de req-047#ac7. Le back end et le front de sty-039 peuvent se construire en parallèle sur le contrat validé, puis s'intégrer avant clôture. La fondation visuelle existe déjà et n'est pas recréée.
  - Raison : Préparation explicitement autorisée par le coordinateur après validation de ftr-027 [déclaré] ; séparer le test de fusion distante évite qu'une simulation de réponse ou une simple minuterie soit prise pour une livraison du besoin. L'ID du préalable runtime manque encore pour sty-093, qui reste draft avec sa question bloquante. Une nouvelle lecture indépendante du découpage et l'acceptation produit restent requises.
  - Décidé par : exécution headless
- **d9** · 2026-11-01 · Verdict global : bon — revue indépendante du découpage : couverture complète des neuf critères de req-047, tranches cohérentes, prérequis acycliques et vérification explicite ; aucune portée retirée. Le contrat présentait deux écarts corrigés sur instruction du coordinateur : le motif du trigramme rejetait demo et la découverte locale dépendait du runtime de conversation. sty-092 et sty-039 portent désormais une découverte de lecture séparée, la résolution exacte de la liaison configurée et les cas sans liaison, doublon ou vault inconnu. Les corrections ont été contrôlées par leur auteur et le schéma OpenAPI fusionné est valide ; elles ne sont pas présentées comme une seconde revue indépendante. sty-093 conserve sa question bloquante sur le préalable de relecture distante et reste draft.
  - Raison : Lecture indépendante des six stories, de req-047, du contrat, des règles de découpage et du code réel LocalChat/ConfiguredVaultCatalogAdapter ; contrôle ciblé sans erreur ni avertissement et couverture complète. La décision ne constitue pas une acceptation produit ni une preuve d'implémentation.
  - Décidé par : reviewer
- **d10** · 2026-11-01 · Verdict : acceptée — le coordinateur accepte explicitement le découpage corrigé et l'interface space-progress après la revue indépendante d9 et les corrections bornées autorisées. Les décisions d8 et d9 ont été relues : la découverte locale de lecture est distincte du runtime, les neuf critères restent couverts et sty-093 reste draft avec son préalable réel non résolu. Cette acceptation autorise la construction des tranches indépendantes, sans prétendre livrer la feature entière.
  - Raison : Décision du coordinateur [déclaré] ; changements de contrat contrôlés par leur auteur, validation OpenAPI fusionnée et exemples canoniques réussis. Aucune seconde revue indépendante ni preuve de fraîcheur distante n'est revendiquée.
  - Décidé par : product
  - Verdict : acceptée
- **d11** · 2026-11-01 · The breakdown workflow has cut the feature's stories.
  - Raison : Revue du découpage et de l'interface space-progress : frontières techniques et contrôles d'accès relus, cas UX sans liaison/indisponibilité définis, périmètre produit conservé et accord explicite du coordinateur après corrections bornées. Confirmation déléguée reviewer en factory=true, sans attribution à des approbateurs humains.
  - Décidé par : reviewer
- **d12** · 2026-11-01 · Each interface change in « Évolutions d'interface » is confirmed by the developer, the UX designer, the PM and the architect, and each confirmation is recorded in the decisions.
  - Raison : Revue du découpage et de l'interface space-progress : frontières techniques et contrôles d'accès relus, cas UX sans liaison/indisponibilité définis, périmètre produit conservé et accord explicite du coordinateur après corrections bornées. Confirmation déléguée reviewer en factory=true, sans attribution à des approbateurs humains.
  - Décidé par : reviewer
- **d13** · 2026-11-01 · Every decision recorded since the feature became `validated`, the breakdown's scope changes included, is reviewed in the acceptance verdict.
  - Raison : Revue du découpage et de l'interface space-progress : frontières techniques et contrôles d'accès relus, cas UX sans liaison/indisponibilité définis, périmètre produit conservé et accord explicite du coordinateur après corrections bornées. Confirmation déléguée reviewer en factory=true, sans attribution à des approbateurs humains.
  - Décidé par : reviewer
- **d14** · 2026-11-01 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque évolution d'interface de « Évolutions d'interface » est confirmée par le Developer, le UX designer, le PM et l'Architect, et chaque confirmation est enregistrée dans les décisions. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d16** · 2026-11-01 · [déclaré] Le coordinateur autorise l'ajout compatible knowledgeType à createConversation : les dix types de progression, exclusif avec artifact ; la conversation stocke knowledgeType et un sujet Documentation suivi du type choisi, les restitue dans création/liste/détail, puis transmet le contexte à l'agent seulement après un envoi explicite. Aucun message, accord ou runtime n'est créé automatiquement. Le consommateur de connexion métier reste fermé tant que ftr-007 ne fournit pas une vraie vérification de session et d'accès.
  - Raison : Reformulation sans balise de remplacement de la même décision autorisée ; l'ancien texte contenait une notation de type que le validateur interprète comme un placeholder.
  - Remplace : ftr-027#d15
  - Décidé par : exécution headless
_1 décision remplacée, voir l'historique._

- **d17** · 2026-11-01 · [déclaré] Le coordinateur accepte la correction issue de la revue indépendante : un changement explicite de sujet ou de contexte efface knowledgeType et son sujet dérivé, y compris vers l'espace entier depuis un contexte limité au type ; la version avance, les lectures et le front reflètent ce changement, et les prochains messages à l'agent ne portent plus l'ancien type. Les KPI restent un type compté et ne sont jamais limités à un seul artefact.
  - Raison : La revue d'intégration a identifié une restriction singleton contraire à req-047 et un ancien sujet conservé après le changement explicite ; corrections backend/frontend autorisées, sans réduction des critères.
  - Décidé par : exécution headless
- **d18** · 2026-11-01 · [déclaré] L’orchestrateur autorise une correction compatible : knowledgeType optionnel dans setConversationContext, exclusif avec artifact, même CAS et aucun envoi automatique ; retour explicite aux types mémorisés et restauration exacte de leurs brouillons. La réponse porte le type accepté. Les refus conservent contexte et brouillon. La vérification finale reste indépendante.
  - Raison : [observé] La revue indépendante constate le défaut de retour au contexte de type, contraire à req-080#ac3.
  - Décidé par : exécution headless
- **d19** · 2026-11-02 · [déclaré] Correction approuvée par l'orchestrateur après revue : cadence serveur au plus 15 s, budget rafraîchissement et admission au plus 10 s, somme au plus 25 s ; polling navigateur toutes les 20 s avec un seul budget de cycle de 10 s. L'échéance serveur part de l'arrivée HTTP et traverse authentification, catalogue, bail et dispatch sans reset ; un espace ne tient pas de moniteur partagé en attendant son clone. Les bornes incompatibles sont refusées et la mesure distante réelle reste requise pour sty-093.
  - Raison : La contre-mesure précédente de 61 034 ms dépasse la promesse de 60 s ; la correction garde 5 s de marge pour dispatch et rendu et préserve les refus explicites sur panne.
  - Décidé par : exécution headless

## Questions ouvertes
