# Cycles de vie des artefacts

Page générée par `tools/lifecycle_page.py` : ne pas la modifier à la main.

Cette page décrit, pour chaque type d'artefact, ses statuts, les passages permis d'un statut à l'autre et les gates pour entrer dans chaque statut.
Ce que certaines équipes appellent la « DoR » et la « DoD » sont les gates `ready` et `done` ; un type qui n'a pas ces statuts a les gates de son premier statut de travail et de son statut final.
Une gate est soit vérifiée par un script (script), soit confirmée par une personne (confirmée) ; dans un vault en mode `factory = true`, elle est confirmée par le verdict enregistré du rôle de relecteur.

## Opportunity

Statuts : new, exploring, validated, dropped.
Statut initial : new.

Passages permis :

- new → exploring
- new → dropped
- exploring → validated
- exploring → dropped
- validated → exploring
- validated → dropped

Gates par statut :

### Opportunity : new

Aucune gate.

### Opportunity : exploring

- Le besoin tient en une phrase « Quand …, je veux …, afin de … ». Au retour de `validated`, une décision dit pourquoi. (script)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)

### Opportunity : validated

- Au moins une demande porte une ligne `Gravité`. (script)
- Au moins une ligne de « Pistes et hypothèses » a son seuil fixé avant et son résultat remplis. (script)

### Opportunity : dropped

- Une décision dit pourquoi l'opportunity est abandonnée. (script)

## PRD

Statuts : draft, active.
Statut initial : draft.

Passages permis :

- draft → active

Gates par statut :

### PRD : draft

Aucune gate.

### PRD : active

- Aucun texte à remplacer ni commentaire de template ne reste. (script)
- Aucune étiquette `[hypothèse]` ne reste hors des décisions et des questions. (script)
- La finalité et les utilisateurs sont renseignés, et le périmètre a une entrée incluse et une exclue. (script)
- Aucune question bloquante n'est ouverte. (script)
- La checklist est validée. (confirmée)

## Outcome

Statuts : draft, active, retired.
Statut initial : draft.

Passages permis :

- draft → active
- draft → retired
- active → retired

Gates par statut :

### Outcome : draft

Aucune gate.

### Outcome : active

- Le `Changement visé` nomme le segment et le changement de son comportement ou de sa perception, et le produit peut l'influencer. (confirmée)
- La ligne en cours de l'`Indicateur` n'a aucune cellule vide ni « à préciser ». (script)
- La ligne en cours de l'`Indicateur` est sans ambiguïté (formule, population, période, unité, direction souhaitée, source), et aucune ligne passée n'a été modifiée. (confirmée)
- Quand `measurement` vaut `available`, la `Référence` a une ligne pour la version en cours de l'indicateur, avec une date et une origine. (script)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)
- Les `Points d'attention` nomment ce que l'optimisation de l'indicateur pourrait dégrader, ou disent en une ligne pourquoi rien ne l'est. (confirmée)

### Outcome : retired

- Aucune feature `draft`, `validated`, `ready` ou `in-progress` ni aucune opportunity vivante ne liste cet outcome dans `outcomes`. (script)
- Le tableau `## Outcomes` du PRD n'a aucune ligne pour cet outcome. (script)

## Product glossary

Statuts : active.
Statut initial : active.

Passages permis :


Gates par statut :

### Product glossary : active

Aucune gate.

## Capability

Statuts : draft, active, retired.
Statut initial : draft.

Passages permis :

- draft → active
- draft → retired
- active → retired

Gates par statut :

### Capability : draft

Aucune gate.

### Capability : active

- Un analyste a approuvé le squelette de capability ; `agf-onboarding` crée la capability directement `active`, après l'approbation de toute la liste par l'analyste (D71). (confirmée)
- L'identifiant est `cap-<nom>` (ASCII en minuscules), identique au nom du dossier et unique ; `cap-nfr` est réservé aux non-functional requirements du produit entier. (script)
- La finalité contient une « Intention : » remplie et « Dans le périmètre » a au moins une ligne. (script)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)

### Capability : retired

- Aucun requirement du dossier n'est `proposed` ou `active`. (script)
- Aucune feature `draft`, `validated`, `ready` ou `in-progress` n'a de requirements dans cette capability. (script)
- Aucun outcome `active` ni aucune opportunity en cours ne nomme encore cette capability dans ses `capabilities` ; sinon ils sont d'abord repointés. (script)
- `cap-nfr` ne peut jamais être retirée. (script)
- Une décision dit pourquoi la capability est retirée. (script)

## Requirement

Statuts : proposed, active, retired.
Statut initial : proposed.

Passages permis :

- proposed → active
- proposed → retired
- active → proposed
- active → retired

Gates par statut :

### Requirement : proposed

- Le champ `kind` vaut `functional` ou `non-functional`, et le corps a la variante correspondante : une phrase dans `## Énoncé` et au moins un critère d'acceptation `ac1`… ; non fonctionnel : Catégorie, Seuil et Vérification renseignés. (script)
- La checklist des requirements est validée. (confirmée)
- Aucun ticket `done` ne cite le requirement, quand il revient de `active`. (script)

### Requirement : active

- Chaque critère d'acceptation (un non-functional requirement en compte un) est cité par un ticket `done` ; aucune condition sur la feature. (script)
- Dans `cap-nfr`, un requirement valant pour tout le produit peut devenir `active` dès qu'il est fusionné, comme une direction (REQ-07.18) : il contraint tous les travaux à venir. (script)
- Ou le requirement décrit un comportement existant : `provenance.verified` vaut `true`, avec `origin` à `direct-observation` (une référence `<dépôt>:<chemin>`) ou `document`. (script)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)
- Une personne confirme le comportement existant, ce qui est enregistré comme une décision (`--confirm`), quand la provenance vérifiée est ce qui active le requirement. (confirmée)

### Requirement : retired

- Le requirement est remplacé par un requirement `active` qui le nomme dans `replaces` ; ou `features` n'est pas vide et chaque feature qui y figure est `dropped` ; ou une décision en vigueur dit pourquoi. (script)

## Journey

Statuts : draft, active, retired.
Statut initial : draft.

Passages permis :

- draft → active
- draft → retired
- active → retired

Gates par statut :

### Journey : draft

Aucune gate.

### Journey : active

- Chaque étape a un identifiant (`s1`, `s2`, ...) et s'appuie sur un requirement ou une capability, ou est marquée `hors produit`. (script)
- Tout ce que la journey cite, dans `capabilities` et dans ses étapes, existe et n'est pas `retired`. (script)
- Aucune question bloquante n'est ouverte. (script)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)
- Chaque étape a une action de l'utilisateur et un résultat visible. (confirmée)
- La journey a un Moment clé et au moins un chemin d'échec ou une alternative, ou dit en une ligne pourquoi aucun ne s'applique. (confirmée)

### Journey : retired

- Aucun écran qui n'est pas `retired` ne nomme la journey dans `journeys`. (script)
- Une décision dit pourquoi la journey est retirée. (script)

## Design

Statuts : draft, active.
Statut initial : draft.

Passages permis :

- draft → active

Gates par statut :

### Design : draft

Aucune gate.

### Design : active

- Le socle (le système d'interface sur lequel le produit s'appuie : un design system de l'entreprise épinglé par `ck:<id>` et sa version, une bibliothèque, ou aucun) est nommé, un écart au design system obligatoire de l'entreprise cite son adr `exception`, et le design n'énonce que ce qui diffère du socle. (confirmée)
- Chaque token que le design, l'experience ou un écran cite est défini dans une table de tokens, avec une valeur ou comme hérité du socle. (confirmée)
- Chaque paire de couleurs qui porte du texte indique son objectif de contraste. (confirmée)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)
- Aucune question bloquante n'est ouverte. (script)

## Experience

Statuts : draft, active.
Statut initial : draft.

Passages permis :

- draft → active

Gates par statut :

### Experience : draft

Aucune gate.

### Experience : active

- Le Support et le système d'interface sont énoncés, et chaque standard d'entreprise qui contraint le front est épinglé par `ck:<id>` et sa version, ou noté « non documenté ». (confirmée)
- Chaque écran de l'index est atteint : son « Accès depuis » est rempli. (script)
- Chaque journey qui n'est pas `retired` est nommée par un écran. (script)
- Chaque composant nommé a une règle de comportement ici et une description visuelle dans le design, ou est repris tel quel du système d'interface. (confirmée)
- Le socle d'accessibilité nomme son niveau cible et les comportements qui l'atteignent. (confirmée)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)
- Aucune question bloquante n'est ouverte. (script)

## Architecture

Statuts : draft, active.
Statut initial : draft.

Passages permis :

- draft → active

Gates par statut :

### Architecture : draft

Aucune gate.

### Architecture : active

- Le paradigme est nommé et ses couches sont reliées à des emplacements dans le code (`<repository>:<chemin>`). (confirmée)
- Au moins un adr `accepted` existe. (script)
- Chaque dimension structurelle dont l'architecture est responsable est décidée, reportée ou posée comme question ouverte, y compris l'enveloppe opérationnelle (déploiement et environnements, stratégie d'infrastructure ou de fournisseur, exploitation). (confirmée)
- Chaque technologie a une version. (script)
- Chaque version est vérifiée. (confirmée)
- Aucune question bloquante n'est ouverte. (script)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)
- La revue du reviewer a eu lieu : le contrôle mécanique, la grille de bonne architecture, l'angle de vérification (versions et adéquation contrôlées, non affirmées) et l'angle adversaire (deux unités respectant tous les adr `accepted` qui se construisent pourtant de façon incompatible), avec le verdict donné en ligne. (confirmée)

## ADR

Statuts : proposed, accepted, superseded.
Statut initial : proposed.

Passages permis :

- proposed → accepted
- accepted → superseded

Gates par statut :

### ADR : proposed

Aucune gate.

### ADR : accepted

- `kind` vaut `decision` ou `exception`, et `supersedes` est vide ou nomme un adr `accepted`. (script)
- Porte sur, Empêche, Règle et Pourquoi sont présents et non vides, et `decided_by` nomme un rôle ; une exception porte aussi Portée de l'exception, Risque et parades et une date `review_before` (`AAAA-MM-JJ`). (script)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)
- La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. (confirmée)
- La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne. (confirmée)

### ADR : superseded

- Un adr `accepted` nomme celui-ci dans `supersedes`. (script)

## Screen

Statuts : draft, active, retired.
Statut initial : draft.

Passages permis :

- draft → active
- draft → retired
- active → retired

Gates par statut :

### Screen : draft

Aucune gate.

### Screen : active

- Accès depuis est rempli : l'écran dit comment l'utilisateur y arrive. (script)
- Chaque état que l'écran peut afficher (vide, chargement, erreur, sans accès, et les autres qui s'appliquent) est listé avec son traitement. (confirmée)
- Chaque état a un identifiant `st<n>` unique dans le fichier, et chaque identifiant de test est en mots minuscules séparés par des tirets, unique dans tous les écrans. (script)
- Chaque élément testable a un identifiant de test. (confirmée)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)
- Aucune question bloquante n'est ouverte. (script)

### Screen : retired

- Aucune story qui n'est pas `done` ou `dropped` ne cite l'écran ni l'un de ses états. (script)

## Feature

Statuts : draft, validated, ready, in-progress, done, dropped.
Statut initial : draft.

Passages permis :

- draft → validated
- draft → dropped
- validated → ready
- validated → draft
- validated → dropped
- ready → in-progress
- ready → validated
- ready → draft
- ready → dropped
- in-progress → done
- in-progress → dropped

Gates par statut :

### Feature : draft

Aucune gate.

### Feature : validated

- 3 à 6 contrôles « terminé quand » sont écrits. (script)
- La solution a au moins une entrée sous « Hors périmètre ». (script)
- La checklist de la feature est validée. (confirmée)
- Au moins un requirement `proposed` nomme cette feature dans son champ `features`. (script)
- Chaque adr que cette feature cite est `accepted`, ou `proposed` avec le verdict du reviewer. (script)
- Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. (confirmée)
- La chasse aux cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans une décision de la feature qui commence par `Chasse aux cas limites (edge-case-hunter) : verdict global <excellent|bon|passable|faible>`. (script)
- L'Architect a aussi relu la feature, parce qu'elle touche l'architecture (elle change une interface, ou elle ou un requirement qui la nomme cite un adr). (confirmée)
- Aucune question bloquante n'est ouverte. (script)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)

### Feature : ready

- Le skill breakdown a découpé les stories de la feature. (script)
- Couverture : chaque critère d'acceptation des functional requirements `proposed` qui nomment cette feature est cité par au moins une de ses stories, et chaque non-functional requirement `proposed` qui la nomme est cité par au moins une story ; un requirement dont le `slice` diffère de celui de la feature est ignoré. (script)
- La décision en vigueur de la feature porte `Verdict : acceptée`. (script)
- L'opportunity que la feature nomme, s'il y en a une, est `validated`. (script)
- Le `budget_days` de la feature est un nombre entier supérieur à 0. (script)
- Chaque évolution d'interface de « Évolutions d'interface » est confirmée par le Developer, le UX designer, le PM et l'Architect, et chaque confirmation est enregistrée dans les décisions. (confirmée)
- Chaque changement cassant a une décision en vigueur qui nomme son interface ; elle dit pourquoi un changement compatible n'était pas possible, avec l'analyse de l'Architect sur l'impact pour les consommateurs. (script)
- Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation. (confirmée)

### Feature : in-progress

- Au moins une story ou un spike de la feature est `in-progress` ou `done`. (script)
- Chaque feature de `depends_on` est `done`. (script)

### Feature : done

- Chaque story, spike et bug du dossier de la feature est `done` ou `dropped`. (script)
- Chaque requirement qui nomme cette feature, dans son slice, est `active` ; un requirement `retired` ne compte pas. (script)
- Chaque feature de `depends_on` est `done`. (script)
- Chaque décision qui vaut pour tout le produit a été reportée dans les décisions permanentes du PRD ou dans l'architecture comme ADR, en citant cette feature. (confirmée)
- L'enveloppe a tenu, ou une décision en vigueur dit qu'elle a été dépassée et ce qui a été coupé ou abandonné. (confirmée)
- Aucune question n'est ouverte. (script)

### Feature : dropped

- Une décision enregistre pourquoi la feature est `dropped`. (script)

## Story

Statuts : draft, ready, in-progress, blocked, done, dropped.
Statut initial : draft.

Passages permis :

- draft → ready
- draft → dropped
- ready → draft
- ready → in-progress
- ready → dropped
- in-progress → ready
- in-progress → blocked
- in-progress → done
- in-progress → dropped
- blocked → ready
- blocked → in-progress
- blocked → dropped

Gates par statut :

### Story : draft

Aucune gate.

### Story : ready

- Pour une story d'une feature, la feature est `ready` ou `in-progress` et sa décision en vigueur porte `Verdict : acceptée`. (script)
- Aucun requirement cité par le ticket n'a `provenance.verified` à false : une personne confirme d'abord le comportement. (script)
- Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. (confirmée)
- Le champ `requirements` n'est pas vide, ou une décision en vigueur dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). (script)
- Au moins un critère existe, cité sous la forme `req-<nnn>#acN` ou écrit comme vérification propre à la story `sty-<nnn>#cN`, et chaque critère cité se résout dans un requirement. (script)
- Chaque critère cité est copié sous sa puce avec son titre et son Gherkin, la copie est figée, et les vérifications propres à la story sont écrites en Gherkin français. (confirmée)
- La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. (confirmée)
- Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. (confirmée)
- Aucune question n'est ouverte et chaque référence se résout. (script)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)
- La checklist est validée. (confirmée)

### Story : in-progress

- Chaque ticket de `depends_on` est `done` ou `in-progress`. (script)

### Story : blocked

- Le ticket a une question ouverte et bloquante. (script)

### Story : done

- Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. (confirmée)
- Aucune question n'est ouverte. (script)

### Story : dropped

- Le ticket porte au moins une décision. (script)

## Spike

Statuts : draft, ready, in-progress, blocked, done, dropped.
Statut initial : draft.

Passages permis :

- draft → ready
- draft → dropped
- ready → draft
- ready → in-progress
- ready → dropped
- in-progress → ready
- in-progress → blocked
- in-progress → done
- in-progress → dropped
- blocked → ready
- blocked → in-progress
- blocked → dropped

Gates par statut :

### Spike : draft

Aucune gate.

### Spike : ready

- Aucun requirement cité par le ticket n'a `provenance.verified` à false : une personne confirme d'abord le comportement. (script)
- La checklist est validée. (confirmée)
- La description nomme la question, qui attend la réponse et la décision qu'elle alimente. (confirmée)
- L'approche a une ligne `Durée maximale :` avec une durée. (script)
- L'approche dit ce à quoi ressemble une réponse suffisante. (confirmée)
- Chaque critère d'acceptation numéroté a une ligne `Vérification :` avec sa preuve. (script)
- Chaque ligne `Vérification :` dit où se trouve la preuve. (confirmée)
- L'analyste a relu le spike avec l'utilisateur. (confirmée)
- Aucune question n'est ouverte. (script)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)

### Spike : in-progress

- Chaque ticket de `depends_on` est `done` ou `in-progress`. (script)

### Spike : blocked

- Le ticket a une question ouverte et bloquante. (script)

### Spike : done

- Chaque critère d'acceptation a été vérifié, et sa ligne `Vérification :` pointe vers l'endroit où se trouve le résultat. (confirmée)
- La réponse est enregistrée là où les tickets en attente peuvent la trouver (un ADR dans l'architecture, une décision dans la feature, ou une décision du spike). (confirmée)
- Les personnes qui doivent accepter la réponse l'ont acceptée, par rôle, dans l'historique des décisions. (confirmée)
- Aucune question n'est ouverte. (script)

### Spike : dropped

- Le ticket porte au moins une décision. (script)

## Bug

Statuts : draft, ready, in-progress, blocked, done, dropped.
Statut initial : draft.

Passages permis :

- draft → ready
- draft → dropped
- ready → draft
- ready → in-progress
- ready → dropped
- in-progress → ready
- in-progress → blocked
- in-progress → done
- in-progress → dropped
- blocked → ready
- blocked → in-progress
- blocked → dropped

Gates par statut :

### Bug : draft

Aucune gate.

### Bug : ready

- Aucun requirement cité par le ticket n'a `provenance.verified` à false : une personne confirme d'abord le comportement. (script)
- La reproduction peut être suivie par quelqu'un qui n'était pas dans la conversation, avec les valeurs obtenues et attendues. (confirmée)
- L'hypothèse de cause nomme l'endroit où se trouve probablement le bug et ne prescrit aucun correctif. (confirmée)
- La sévérité (`severity`) vaut `P0`, `P1`, `P2` ou `P3`. (script)
- Le corps donne une raison en une ligne de la sévérité. (confirmée)
- Le champ `requirements` liste le ou les requirements que le bug casse, ou la description dit que le comportement cassé n'est pas encore documenté. (confirmée)
- Les critères d'acceptation portent les trois titres : comportement attendu, tests qui couvrent le correctif, aucun changement nécessaire. (script)
- Les critères d'acceptation sont exécutables. (confirmée)
- Aucune question n'est ouverte. (script)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)

### Bug : in-progress

- Chaque ticket de `depends_on` est `done` ou `in-progress`. (script)

### Bug : blocked

- Le ticket a une question ouverte et bloquante. (script)

### Bug : done

- Soit les critères 1 et 2 sont tenus, soit le critère 3 est tenu et sa preuve est enregistrée dans une décision. (confirmée)
- Aucune question n'est ouverte. (script)

### Bug : dropped

- Le ticket porte au moins une décision. (script)
