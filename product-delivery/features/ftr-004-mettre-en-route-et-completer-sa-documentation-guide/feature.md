---
id: ftr-004
type: feature
title: Mettre en route et compléter sa documentation, guidé
status: ready
template_version: 5
kpis: [kpi-001]
depends_on: [ftr-001, ftr-002]
---

# ftr-004 · Mettre en route et compléter sa documentation, guidé

## Pourquoi

Le premier usage de la plateforme est de finir la documentation du produit pour s'en servir dans une future feature, et la prise en main doit être ultra facile, sans configuration `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `cap-administration#d4`, `cap-administration#d5`).
Les product owners et les business analysts d'un trigramme font ce travail ensemble, après que le tech lead a branché l'espace.

## Résultat attendu

L'équipe d'un trigramme passe d'un espace branché à une documentation complète en suivant le setup guidé et la progression, sans aide extérieure.

| KPI | Valeur de départ | Cible | Date cible | Garde-fou |
|---|---|---|---|---|
| kpi-001 | référence de kpi-001 | chaque membre de l'équipe d'agf-studio actif avec un agent pendant la mise en route `[hypothèse]` | à préciser | rétention à 4 semaines, nommée dans kpi-001 |

## Périmètre

**Dans le périmètre**

- Le setup guidé en deux temps, collectif et reprenable, qui peut être sauté (`jrn-012`).
- La progression de l'espace sur l'accueil et dans la navigation, dans l'ordre de la méthode, jusqu'à « Documentation complète » ; elle guide et ne bloque rien (`cap-administration#d6`, `jrn-014`).

**Hors périmètre**

- Les connexions elles-mêmes (jetons, repositories) : feature du branchement de l'espace.
- Les types de la livraison dans la progression : seuls ceux de la connaissance produit comptent (`jrn-012#d1`).
- Un état de l'espace « en attente de nouvelles opportunités » ou une question automatique du super agent à la fin : retirés (`jrn-014#d2`).
- Cette feature est de la tranche partagée (`prd#d32`).

**Contraintes**

- Chaque étape qui écrit un artefact passe par une conversation et « OK » (feature de la discussion avec un agent, `adr-042`).

## Évolutions de contrat

| Contrat | Fichier | Nature | Story |
|---|---|---|---|
| `space-setup` | `space-setup.yaml` | compatible | |
| `space-progress` | `space-progress.yaml` | compatible | |

`space-setup` et `space-progress` sont de nouvelles routes de la section « Contrats » de l'architecture, écrites en entier dans `contracts/` (`adr-058`).

## Terminé quand

1. Le setup guidé propose d'abord les connexions au tech lead, puis les étapes collectives dans l'ordre (`req-046#ac1`).
2. Le setup reprend à la première étape non faite, et une étape faite l'est pour tous les membres (`req-046#ac2`).
3. La progression marque chaque type de la connaissance produit fait ou à faire (`req-047#ac1`).
4. Quand chaque type a au moins un artefact, la progression affiche « Documentation complète », et une conversation ou une feature reste possible à tout moment (`req-047#ac2`).
5. L'équipe d'agf-studio passe de l'espace branché au premier PRD fusionné en suivant le setup (`jrn-012#s5`).

## Décisions

- **d1** · 2026-10-20 · La feature est de la tranche partagée ; la progression y est simplifiée : elle guide et ne bloque rien, sans état « en attente de nouvelles opportunités » ni question automatique du super agent.
  - Raison : prd#d32 et cap-administration#d6, décisions du product owner d'agf-studio [déclaré] (2026-10-20) ; jrn-014#d2.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-10-22 · Trois cas limites de la revue ftr-004#d3 reçoivent la valeur par défaut qui découle des textes, tant que le product owner n'a pas répondu [hypothèse] : deux membres qui font la même étape en même temps la rendent faite une seule fois pour tous ; l'étape inbox sans document à déposer est faite (jrn-012, variante « Aucun document à déposer ») ; la progression ne compte que les artefacts fusionnés dans le vault, pas ceux d'une conversation sans « OK » (jrn-014#s4).
  - Raison : Défauts lus dans req-046#ac2 (une étape faite l'est pour tous), dans les variantes de jrn-012 et dans jrn-014#s4 ; revue cas limites de la feature, exécution headless demandée par le coordinateur, 2026-10-22. À confirmer ou à remplacer par le product owner d'agf-studio avec les réponses à ftr-004#q3 et ftr-004#q5.
  - Décidé par : business analyst (exécution headless, coordinateur, 2026-10-22)
- **d3** · 2026-10-22 · Revue cas limites (lentille edge-case-hunter) de la feature et de req-046 et req-047 : verdict passable. Un constat élevé : req-047 n'a aucun critère qui prouve que la progression laisse ouvrir une conversation et créer une feature quand la documentation est incomplète (ftr-004#q1). Cinq moyens : le saut du setup (portée, qui, reprise, saut avant les connexions, et aucun contrôle « terminé quand » du saut) ftr-004#q2 ; la définition d'une étape faite et du setup terminé ftr-004#q3 ; les rôles et l'ordre des étapes ftr-004#q4 ; ce qui compte comme « au moins un artefact » ftr-004#q5 ; l'endroit d'affichage, le vault illisible et la fraîcheur de la progression ftr-004#q6. Trois cas limites reçoivent un défaut tagué [hypothèse] (ftr-004#d2). Un faible sans correction : la feature dépend de ftr-001 et ftr-002 mais l'étape des repositories liés montre ce que livre ftr-005 (req-027), qui n'est pas dans depends_on. Aucune question bloquante, aucune correction appliquée : req-046 et req-047 restent proposed. L'architecte n'a pas relu la feature, dont les contrats du setup et de la progression restent à définir (architecture#q33) : cette moitié de la ligne de gate n'est pas confirmée.
  - Raison : Gate de la feature : la lentille edge-case-hunter doit avoir tourné avant validated ; revue faite en exécution headless pour le coordinateur le 2026-10-22, requirements et feature lus en entier, bords parcourus par classes (rôles, transitions interdites, répétitions, actions concurrentes, rejets, bornes, données absentes).
  - Décidé par : business analyst (exécution headless, coordinateur, 2026-10-22)
- **d4** · 2026-10-22 · ftr-004 est validée avec réserves par le coordinateur, par délégation du product owner (2026-10-21) : la revue cas limites (d3) a ouvert q1 à q6, non bloquantes ; la liste de contrôle de la feature échoue sur les évolutions de contrat (« À définir par l'architecte »), la date cible du KPI et les alternatives de d1 ; les listes de contrôle de req-046 et req-047 échouent sur la couverture des rôles, des répétitions et des données absentes (q1 à q6) ; l'architecte n'a pas relu la feature. Ces trous sont confiés au découpage de la factory (revue de spec avec correction des requirements, étapes ux et architect) et le product owner relit ce découpage. La feature reste de la tranche partagée et dépend de ftr-001 et ftr-002 : sa construction attend leur avancement.
  - Raison : Le mainteneur a demandé le 2026-10-22 que ftr-004 soit découpée puis construite par la factory ; le workflow de design porte une revue de spec avec un tour de correction des requirements, et une validation sans réserve demanderait d'abord le travail du product owner sur q1 à q6.
  - Alternatives écartées : Attendre les réponses du product owner à q1-q6 avant de valider (rejeté : le mainteneur veut tester le découpage par la factory maintenant) ; valider sans réserve (rejeté : deux lignes de la porte ne tiennent pas).
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d5** · 2026-10-22 · Passage au statut validated confirmé : 3 à 6 contrôles « terminé quand » sont écrits, chacun observable sans ouvrir une story. ; Le périmètre a au moins une entrée sous « hors périmètre ». ; La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions ; l'architecte l'a aussi relue si elle touche l'architecture. ; Aucune question ouverte ne bloque le découpage en stories.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d6** · 2026-10-22 · Découpage en huit stories de comportement, sans story de mise en place ni de contrat ni spike, laissées en draft : progression sty-039 (traceur, back end et front end), sty-040, sty-041, sty-042 (front end) ; setup sty-043 (traceur du setup, back end et front end), sty-044, sty-045, sty-046. Deux chaînes en parallèle : la progression (sty-039 puis sty-040, sty-041, sty-042 en parallèle) et le setup (sty-043 puis sty-044 et sty-045 en parallèle, puis sty-046, qui attend aussi sty-039). Rôle builder partout ; repositories inférés des périmètres et de l architecture [hypothèse] (la progression et le setup lisent le vault par le back end et s affichent dans le front end). Portée reportée : les contrats du setup et de la progression (ftr-004#q7), la gestion des états quand le vault est illisible ou que le setup est terminé (ftr-004#q3, ftr-004#q6), les rôles qui peuvent sauter le setup (ftr-004#q2) : aucune story ne les tranche. sty-041 couvre par trois critères propres la partie de req-047 qu aucun critère ne prouve (ftr-004#q1) [hypothèse].
  - Raison : Découpage demandé en exécution headless par le coordinateur (2026-10-22) ; clones absents, donc état du code inconnu (sty-039#q1, sty-043#q1) ; Évolutions de contrat à définir par l architecte (architecture#q33).
  - Décidé par : exécution headless
- **d8** · 2026-10-22 · The breakdown workflow has cut the feature's stories.
  - Raison : Revue de spec : ftr-004#d6 découpe la feature en huit stories (sty-039 à sty-046) et la couverture des critères de req-046 et req-047 passe (transition.py).
  - Décidé par : reviewer
- **d9** · 2026-10-22 · Each breaking change has a decision saying why a compatible change was not possible, with the architect's analysis of the impact on the consumers.
  - Raison : Revue de spec : les deux lignes d'« Évolutions de contrat » (space-setup, space-progress) sont compatibles, de nouvelles routes sans consommateur existant ; aucun changement cassant n'appelle de décision.
  - Décidé par : reviewer
- **d11** · 2026-10-22 · Revue de design de ftr-004, nouveau passage (lentille critique, angles développeur, UX designer, product manager et architecte) sur la feature, req-046, req-047, sty-039 à sty-046, les contrats space-setup et space-progress et les écrans sc-012 et sc-015 : verdict bon. Corrigés depuis ftr-004#d7 : chemins d'échec 503 couverts (sty-039#c1, sty-043#c1), contrats cités par sty-039 et sty-043, questions des stories closes en décisions [hypothèse] (sty-039#d5, sty-043#d4), sty-041#c3 vérifiable par le champ subject du contrat conversations (sty-041#d5). Aucun constat critique ni élevé. Moyens : (1) space-progress fonde la fraîcheur (« vu à la lecture suivante, le HEAD ayant changé ») sur adr-027, superseded par adr-038, alors qu'adr-023, accepted, relit le HEAD au démarrage, sur « actualiser » et périodiquement ; les deux contrats citent adr-033, superseded par adr-043, pour le délai de 10 s (correction : citer adr-043 et adr-023, et aligner la fraîcheur sur adr-023 ou poser la question à l'architecte) ; (2) colonne Story vide dans « Évolutions de contrat », ftr-004#q7 périmée, et sty-044, sty-045, sty-046 utilisent getSpaceSetup ou updateSpaceSetup sans citer space-setup (correction : space-progress → sty-039, space-setup → sty-043 par agf-breakdown, clore q7, citer le contrat dans les trois stories) ; (3) sty-040 a un critère, sty-042, sty-043 et sty-046 deux, sous les 3 à 8 de la checklist, et aucune story ne couvre les refus 400 et 422 (setup-step-derived) d'updateSpaceSetup (correction : critères de borne et d'échec) ; (4) sty-044#c3 tranche ftr-004#q4 et sty-046 (démarrage fait par le PRD fusionné) tranche ftr-004#q3 sans décision [hypothèse] dans la story (correction : décisions [hypothèse] par agf-ticket) ; (5) sc-012 n'a pas d'identifiant de test pour reprendre le setup (sty-045#c1) ni pour déclarer inbox ou configuration faite (sty-044#c2) (correction : par agf-ux) ; (6) sty-041#c2 « comme si la documentation était complète » n'est pas un observable (correction : nommer la réponse attendue). Faibles : le schéma Problem des deux contrats dit « la même dans tous les contrats de ftr-003 » ; sty-041#c3 porte un comportement durable qu'aucun critère de req-047 ne porte ; la description de sty-043 fait deux phrases. Aucune correction appliquée ; la ligne de gate des évolutions de contrat n'est pas confirmée tant que le constat (1) tient.
  - Raison : Revue de spec de la factory sur le design de ftr-004 (agf-review, exécution headless, 2026-10-22) ; dimensions : développeur mince, UX designer correcte, product manager correcte, architecte correcte ; remplace le verdict de la revue précédente.
  - Remplace : ftr-004#d7
  - Décidé par : reviewer
_2 décisions remplacées, voir l'historique._

- **d12** · 2026-10-22 · Acceptation de ftr-004 pour la construction par le product manager, nouveau passage : verdict global bon. Les huit stories (sty-039 à sty-046), inchangées depuis ftr-004#d10, couvrent chaque critère de req-046 et req-047 (couverture vérifiée par transition.py) et les cinq contrôles « terminé quand ». La seule décision enregistrée depuis le verdict en vigueur, la revue de design ftr-004#d11 (verdict bon, aucun constat critique ni élevé), est relue ; ses constats moyens sont repris ci-dessous et n'empêchent pas la construction. Tests d'acceptation acceptés : agf-studio-acceptance@b145904136a5b12f18212806fe90fd1511d8d941.
  - Raison : Dimensions : valeur et résultat attendu correcte ; périmètre et couverture solide ; stories correcte ; contrats correcte ; décisions depuis le verdict en vigueur (d11) relues. Constats : [contrats] moyenne · space-progress et space-setup citent adr-027 et adr-033, tous deux superseded (par adr-038 et adr-043), et la fraîcheur de la progression (« vu à la lecture suivante ») ne suit pas adr-023 (ftr-004#d11 constat 1) — Correction : agf-architecture cite adr-043 et adr-023 dans les deux contrats et aligne la fraîcheur, ou répond à ftr-004#q6 ; tant que ce constat tient, la confirmation des évolutions de contrat reste à faire. [contrats] moyenne · colonne Story vide dans « Évolutions de contrat », ftr-004#q7 périmée, sty-044, sty-045 et sty-046 n'y citent pas space-setup — Correction : agf-breakdown remplit space-progress → sty-039, space-setup → sty-043, q7 close, contrat cité dans les trois stories. [stories] moyenne · sty-040 a un critère, sty-042, sty-043 et sty-046 deux, et aucune story ne couvre les refus 400 et 422 d'updateSpaceSetup (ftr-004#d11 constat 3) — Correction : agf-ticket ajoute critères de borne et d'échec. [stories] moyenne · sty-044#c3 et sty-046 tranchent ftr-004#q4 et ftr-004#q3 sans décision [hypothèse], et sty-041#c2 n'est pas observable — Correction : agf-ticket. [expérience] moyenne · sc-012 sans identifiant de test pour reprendre le setup ni déclarer inbox ou configuration faite — Correction : agf-ux. [hypothèses] moyenne · ftr-004#q1 à q6 restent ouvertes et les défauts de ftr-004#d2 sont des [hypothèse] — Correction : réponses du product owner avant la clôture. [livraison] faible · ftr-004#q8 (lecture bornée de .git/HEAD) et dépendance à ftr-002, encore validated — Correction : réponse devops avant le test 503, construction ordonnée après ftr-002. Aucun constat critique ni élevé.
  - Remplace : ftr-004#d10
  - Décidé par : product
  - Verdict : acceptée
  - Tests d'acceptation : agf-studio-acceptance@b145904136a5b12f18212806fe90fd1511d8d941
- **d13** · 2026-10-22 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque évolution de contrat de « Évolutions de contrat » est confirmée par le développeur, le UX designer, le PM et l'architecte, et chaque confirmation est enregistrée dans les décisions. ; Chaque changement cassant a une décision qui dit pourquoi un changement compatible n'était pas possible, avec l'analyse de l'architecte sur l'impact pour les consommateurs. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par product
  - Décidé par : product

## Questions ouvertes

- **q1** · 2026-10-22 · open · À propos de req-047 (lentille cas limites, gravité élevée) : l'exigence dit que la progression « ne doit empêcher ni une conversation ni la création d'une feature », mais aucun critère ne le prouve quand la documentation est incomplète (ac1 et ac3 s'arrêtent à l'affichage, ac2 ne couvre que la conversation une fois la documentation complète) et aucun ne couvre la création d'une feature. Un ticket peut donc bloquer une conversation ou une feature tant qu'un type manque et passer tous les critères. Faut-il ajouter à req-047 un critère « type manquant : une conversation s'ouvre et une feature se crée » ?
  - Posée par : business analyst (exécution headless, coordinateur, 2026-10-22)
  - Responsable : business analyst
  - Bloquante : non
- **q2** · 2026-10-22 · open · À propos de req-046#ac3 (lentille cas limites, gravité moyenne) : le saut du setup ne dit pas si c'est le setup de l'espace pour tous les membres ou celui du seul membre qui saute, ni qui peut sauter (tout membre ou le tech lead seul), ni ce qui se passe ensuite : reprise du setup (jrn-012, variante « Setup sauté »), progression toujours visible, saut avant que les connexions soient faites (l'espace s'ouvre sans repositories liés). Aucun critère ne le couvre et aucun contrôle « terminé quand » de la feature ne prouve le saut, pourtant dans son périmètre. Qui peut sauter, pour qui, et le setup peut-il reprendre après un saut ?
  - Posée par : business analyst (exécution headless, coordinateur, 2026-10-22)
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q3** · 2026-10-22 · open · À propos de req-046 (lentille cas limites, gravité moyenne) : « étape faite » et « setup terminé » ne sont pas définis. Qu'est-ce qui rend faite chacune des cinq étapes (connexions, repositories liés, inbox, configuration, démarrage), par exemple un repository lié au moins, un document déposé, un premier PRD fusionné ? Une étape faite redevient-elle à faire quand sa cause disparaît (jeton expiré, req-045, ou repository délié) ? Et que montre l'espace quand les cinq étapes sont faites : le setup disparaît-il, et un membre qui l'ouvre ensuite voit-il quoi ?
  - Posée par : business analyst (exécution headless, coordinateur, 2026-10-22)
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q4** · 2026-10-22 · open · À propos de req-046#ac1 et ac2 (lentille cas limites, gravité moyenne) : les rôles et l'ordre du setup ne sont pas décidés. Tant que les connexions ne sont pas faites, un membre qui n'est pas tech lead voit-il les étapes collectives, et peut-il les faire ? Si le tech lead est absent, le setup attend-il ? Quand une étape est faite avant la précédente (configuration avant inbox), le setup reprend-il à la première étape non faite dans l'ordre, et l'étape faite reste-t-elle faite ?
  - Posée par : business analyst (exécution headless, coordinateur, 2026-10-22)
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q5** · 2026-10-22 · open · À propos de req-047 (lentille cas limites, gravité moyenne) : « au moins un artefact » d'un type ne dit pas ce qui compte. Un artefact `retired` ou `dropped` compte-t-il ? Un document vivant (design, experience, architecture, glossaire du produit) créé vide par l'initialisation d'un vault compte-t-il comme fait ? Si le dernier artefact d'un type est retiré, « Documentation complète » disparaît-il ?
  - Posée par : business analyst (exécution headless, coordinateur, 2026-10-22)
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q6** · 2026-10-22 · open · À propos de req-047 et de la feature (lentille cas limites, gravité moyenne) : ni l'exigence ni ses critères ne disent où la progression s'affiche (le périmètre de la feature dit « sur l'accueil et dans la navigation »), ni ce qu'elle montre quand le vault est illisible ou injoignable (tout « à faire » serait faux), ni quand elle se met à jour après la fusion d'un collègue. Que montre la progression quand le vault ne peut pas être lu, et à quel moment un membre voit-il l'artefact qu'un collègue vient de fusionner ?
  - Posée par : business analyst (exécution headless, coordinateur, 2026-10-22)
  - Responsable : UX designer
  - Bloquante : non
- **q7** · 2026-10-22 · open · À propos des contrats (architecture#q33) : aucune ligne d Évolutions de contrat n existe, donc aucune story de contrat n est cutée. Les routes de l état du setup et de la progression (sty-039, sty-043, sty-044, sty-045, sty-046) n ont ni fichier dans le dossier contracts/ de la feature ni ligne dans la section Contrats de l architecture. Quels contrats ces routes ajoutent-elles ? Les stories du back end attendent la réponse de l architecte pour citer le contrat.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
- **q8** · 2026-10-22 · open · l'étape devops n'a rien changé ; constat du testeur : DEVOPS: confirmer que l'image du back lit `.git/HEAD` du vault monté, avec un délai de lecture borné (10 s [hypothèse], adr-033). Sinon le blocage du tube nommé ne produit pas le 503. Il faudrait alors que la pile offre un autre moyen de ralentir la lecture du vault.
  - Posée par : exécution headless
  - Responsable : devops
  - Bloquante : non
- **q9** · 2026-10-22 · open · ftr-004 ne peut pas passer prête : transition.py stories ftr-004 ready: no confirmation for 'The title says what exists or works when the story is done, and the description is one sentence.'
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : oui
- **q10** · 2026-10-22 · open · ftr-004 ne peut pas passer prête : transition.py stories ftr-004 ready: no confirmation for 'The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.'
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : oui
- **q11** · 2026-10-22 · open · ftr-004 ne peut pas passer prête : transition.py stories ftr-004 ready: no confirmation for 'Each assumption is settled with the user or kept as a decision tagged `[hypothèse]`; no question is open; every reference resolves.'
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : oui
- **q12** · 2026-10-22 · open · ftr-004 ne peut pas passer prête : transition.py stories ftr-004 ready: no confirmation for 'The checklist passes, and for a story in a feature, the feature is not `dropped`.'
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : oui
