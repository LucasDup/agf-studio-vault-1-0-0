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

Aucune gate.

### Opportunity : validated

- La section Ampleur est remplie avec ses quatre lignes (portée, fréquence, gravité, preuve). (confirmée)
- La section Pistes liste au moins une piste. (confirmée)
- Le tableau `Hypothèses et expériences` contient au moins un essai, avec son seuil fixé avant qu'il soit lancé et son résultat. (confirmée)

### Opportunity : dropped

- La section Disposition donne la raison. (confirmée)

## PRD

Statuts : draft, active.
Statut initial : draft.

Passages permis :

- draft → active

Gates par statut :

### PRD : draft

Aucune gate.

### PRD : active

- Aucun texte à remplacer ni étiquette `[HYPOTHÈSE]` ne reste non résolu : chacun est confirmé, ou déplacé dans `## Questions ouvertes` avec un responsable. (confirmée)
- L'objectif, les utilisateurs et le périmètre inclus et exclu sont renseignés, et la checklist est validée. (confirmée)
- Le tableau `## Outcomes` nomme une north star et au moins un garde-fou, le Rôle de chaque ligne étant choisi par le responsable produit. (confirmée)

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
- La ligne en cours de l'`Indicateur` est renseignée et sans ambiguïté (formule, population, période, unité, sens d'amélioration, source), et aucune ligne passée n'a été modifiée. (confirmée)
- Quand `measurement` vaut `available`, la `Référence` donne la valeur de départ de la version en cours de l'indicateur, avec sa date et son origine ; sinon aucune valeur de départ n'est inventée. (confirmée)
- Les `Effets pervers` nomment ce que l'optimisation de l'indicateur pourrait dégrader, ou disent en une ligne pourquoi rien ne l'est. (confirmée)

### Outcome : retired

- Aucune feature `draft`, `validated`, `ready` ou `in-progress` ni aucune opportunity vivante ne liste encore cet outcome dans `outcomes`, ou ce lien est changé dans le même mouvement. (confirmée)
- Le tableau `## Outcomes` du PRD ne pilote plus cet outcome, ou sa ligne est changée dans le même mouvement. (confirmée)

## Source

Statuts : active, retired.
Statut initial : active.

Passages permis :

- active → retired

Gates par statut :

### Source : active

Aucune gate.

### Source : retired

Aucune gate.

## Product glossary

Statuts : active.
Statut initial : active.

Passages permis :


Gates par statut :

### Product glossary : active

- Le fichier contient au moins un terme. (confirmée)
- Chaque terme a une définition d'une ou deux phrases qui n'emploie pas le terme lui-même. (confirmée)
- Aucun terme n'apparaît deux fois, ni comme entrée ni parmi les synonymes à éviter d'une autre entrée. (confirmée)
- Chaque terme lié est lui-même une entrée du glossaire. (confirmée)
- Les termes sont par ordre alphabétique. (confirmée)
- Le modèle conceptuel, quand il existe, n'a ni attribut ni clé, et ses entités sont des termes du glossaire. (confirmée)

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

- la capability passe de `draft` à `active` une fois que l'analyste a approuvé le squelette de capability ; `agf-onboarding` crée la capability directement `active`, après l'approbation de toute la liste par l'analyste (D71). (confirmée)
- L'identifiant est `cap-<nom-descriptif>` (ASCII en minuscules, mot français), unique et identique au nom du dossier ; `cap-nfr` est réservé aux non-functional requirements du produit entier. (confirmée)
- Le squelette de capability énonce une intention et au moins une ligne d'inclusion ou d'exclusion ; le signal de succès et les utilisateurs servis sont facultatifs. (confirmée)

### Capability : retired

- Aucun requirement du dossier n'est `proposed` ou `active`. (script)
- Aucune feature `draft`, `validated`, `ready` ou `in-progress` n'a de requirements dans cette capability. (script)
- Aucun outcome `active` ni aucune opportunity en cours ne nomme encore cette capability dans ses `capabilities` ; sinon ils sont d'abord repointés. (script)
- `cap-nfr` ne peut jamais être retirée. (script)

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

- Le champ `kind` vaut `functional` ou `non-functional`, et le corps a la variante correspondante. (confirmée)
- Fonctionnelle : une phrase EARS et au moins un critère d'acceptation `ac1`… ; non fonctionnelle : catégorie, seuil et méthode de vérification. (confirmée)
- La checklist des requirements est validée. (confirmée)
- Aucun ticket `done` ne cite le requirement, quand il revient de `active`. (script)

### Requirement : active

- Chaque critère d'acceptation (un non-functional requirement en compte un) est cité par un ticket `done` ; aucune condition sur la feature. (script)
- Dans `cap-nfr`, un requirement valant pour tout le produit peut devenir `active` dès qu'elle est fusionnée, comme une direction (REQ-07.18) : elle contraint tous les travaux à venir. (script)
- Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. (confirmée)
- Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation. (confirmée)

### Requirement : retired

- Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. (confirmée)
- Le fichier est conservé, jamais supprimé. (confirmée)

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

- Chaque étape a un identifiant (`s1`, `s2`, ...), une action de l'utilisateur, un résultat visible et, dans le corps, au moins un requirement ou une capability sur laquelle elle s'appuie, sauf si l'étape est marquée hors du produit. (confirmée)
- Chaque requirement ou capability cité par une étape existe et n'est pas `retired`. (confirmée)
- La journey a un temps fort et au moins un chemin d'échec ou une alternative, ou dit en une ligne pourquoi aucun ne s'applique. (confirmée)
- Chaque capability de `capabilities` existe et n'est pas `retired`. (confirmée)

### Journey : retired

- Aucun autre artefact ne s'appuie encore sur la journey comme référence d'un requirement, ou la raison est enregistrée dans la journey. (confirmée)

## Design

Statuts : draft, active.
Statut initial : draft.

Passages permis :

- draft → active

Gates par statut :

### Design : draft

Aucune gate.

### Design : active

- Le système d'interface sur lequel le produit s'appuie est nommé (un design system de l'entreprise épinglé par `ck:<id>` et sa version, une bibliothèque, ou aucun), et le design n'énonce que ce qui en diffère. (confirmée)
- Chaque token que le design ou l'experience cite est défini dans une table de tokens, avec une valeur ou comme hérité du système d'interface. (confirmée)
- Chaque paire de couleurs qui porte du texte indique son objectif de contraste. (confirmée)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)
- Aucune question ouverte bloquante ne subsiste. (confirmée)

## Experience

Statuts : draft, active.
Statut initial : draft.

Passages permis :

- draft → active

Gates par statut :

### Experience : draft

Aucune gate.

### Experience : active

- Le format d'écran et le système d'interface sont énoncés, et chaque standard d'entreprise qui contraint le front est épinglé par `ck:<id>` et sa version, ou noté « non documenté ». (confirmée)
- Chaque écran de l'index est atteint depuis quelque part. (confirmée)
- Chaque journey qui n'est pas `retired` est nommée par un écran. (script)
- Chaque composant nommé a une règle de comportement ici et une description visuelle dans le design, ou est repris tel quel du système d'interface. (confirmée)
- Le socle d'accessibilité nomme son niveau cible et les comportements qui l'atteignent. (confirmée)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)
- Aucune question ouverte bloquante ne subsiste. (confirmée)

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
- Chaque technologie nommée a une version vérifiée au moment de la rédaction. (confirmée)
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
- Porte sur, Empêche, Règle, Pourquoi, Depuis et Décidé par sont présents et non vides ; une exception porte aussi Portée de l'exception, Risque et parades et À revoir avant le ; les dates sont au format `AAAA-MM-JJ`. (script)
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

- L'écran dit comment l'utilisateur y arrive (Accès depuis). (confirmée)
- Chaque état que l'écran peut afficher (vide, chargement, erreur, sans accès, et les autres qui s'appliquent) est listé avec son traitement. (confirmée)
- Chaque état a un identifiant `st<n>` unique dans le fichier, et chaque élément testable un `data-testid` en mots minuscules séparés par des tirets, unique dans tous les écrans. (script)
- Aucun texte à remplacer ni commentaire de template ne subsiste. (script)
- Aucune question ouverte bloquante ne subsiste. (confirmée)

### Screen : retired

- Aucune story qui n'est pas `done` ou `dropped` ne cite l'écran ni l'un de ses états. (confirmée)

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
- La solution a au moins une entrée sous « Exclu ». (script)
- La checklist de la feature est validée. (confirmée)
- Au moins un requirement nomme cette feature dans son champ `features`. (script)
- Chaque adr que cette feature cite est `accepted`, ou `proposed` avec le verdict du reviewer. (script)
- Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. (confirmée)
- La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions. (confirmée)
- L'Architect a aussi relu la feature, parce qu'elle touche l'architecture (elle change une interface, ou elle ou un requirement qui la nomme cite un adr). (confirmée)
- Aucune question bloquante n'est ouverte. (script)

### Feature : ready

- Le skill breakdown a découpé les stories de la feature. (confirmée)
- Couverture : chaque critère d'acceptation des functional requirements `proposed` qui nomment cette feature est cité par au moins une de ses stories, et chaque non-functional requirement `proposed` qui la nomme est cité par au moins une story ; un requirement dont le `slice` diffère de celui de la feature est ignoré. (script)
- La décision en vigueur de la feature porte `Verdict : acceptée`. (script)
- L'opportunity que la feature nomme, s'il y en a une, est `validated`. (script)
- Le `budget_days` de la feature est un nombre entier supérieur à 0 (features en version de template 8 ou plus). (script)
- Chaque évolution d'interface de « Évolutions d'interface » est confirmée par le Developer, le UX designer, le PM et l'Architect, et chaque confirmation est enregistrée dans les décisions. (confirmée)
- Chaque changement cassant a une décision qui dit pourquoi un changement compatible n'était pas possible, avec l'analyse de l'Architect sur l'impact pour les consommateurs. (confirmée)
- Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation. (confirmée)

### Feature : in-progress

- Au moins une story ou un spike de la feature est `in-progress` ou `done`. (script)

### Feature : done

- Chaque story, spike et bug du dossier de la feature est `done` ou `dropped`. (script)
- Chaque décision qui vaut pour tout le produit a été reportée dans les décisions permanentes du PRD ou dans l'architecture comme ADR, en citant cette feature. (confirmée)
- L'enveloppe a tenu, ou une décision en vigueur dit qu'elle a été dépassée et ce qui a été coupé ou abandonné. (confirmée)
- Aucune question n'est ouverte. (script)

### Feature : dropped

- Une décision enregistre pourquoi la feature est `dropped`. (script)
- Les requirements que seule cette feature met en œuvre sont retirés par le skill capability. (confirmée)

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
- Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). (confirmée)
- Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. (confirmée)
- La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. (confirmée)
- Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. (confirmée)
- Aucune question n'est ouverte et chaque référence se résout. (script)
- La checklist est validée. (confirmée)

### Story : in-progress

- La story était `ready`, et chaque ticket de `depends_on` est `done` ou `in-progress`. (script)

### Story : blocked

- Le ticket a une question ouverte et bloquante : elle dit ce qui le bloque, et son responsable est celui qui peut la lever. (script)

### Story : done

- Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. (confirmée)
- Aucune question n'est ouverte. (script)
- La story n'est jamais remise au goût d'un template plus récent une fois `done`. (confirmée)

### Story : dropped

- Une décision enregistre pourquoi le ticket est `dropped` (retiré de la feature, ne sera pas corrigé, doublon). (script)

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
- L'approche fixe une durée limitée et ce à quoi ressemble une réponse suffisante. (confirmée)
- Chaque critère d'acceptation a une ligne `Vérification :` qui dit où se trouve la preuve. (confirmée)
- L'analyste a relu le spike avec l'utilisateur. (confirmée)

### Spike : in-progress

- Le spike était `ready`, et chaque ticket de `depends_on` est `done` ou `in-progress`. (script)

### Spike : blocked

- Le ticket a une question ouverte et bloquante : elle dit ce qui le bloque, et son responsable est celui qui peut la lever. (script)

### Spike : done

- Chaque critère d'acceptation a été vérifié, et sa ligne `Vérification :` pointe vers l'endroit où se trouve le résultat. (confirmée)
- La réponse est enregistrée là où les tickets en attente peuvent la trouver (un ADR dans l'architecture, une décision dans la feature, ou une décision du spike). (confirmée)
- Les personnes qui doivent accepter la réponse l'ont acceptée, par rôle, dans l'historique des décisions. (confirmée)
- Aucune question n'est ouverte. (script)

### Spike : dropped

- Une décision enregistre pourquoi le ticket est `dropped` (retiré de la feature, ne sera pas corrigé, doublon). (script)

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
- L'hypothèse de cause nomme l'endroit où se trouve probablement le défaut et ne prescrit aucun correctif. (confirmée)
- La sévérité (`severity`) est renseignée, avec une raison en une ligne dans le corps. (confirmée)
- Le champ `requirements` liste le ou les requirements que le bug casse, ou la description dit que le comportement cassé n'est pas encore documenté. (confirmée)
- Les critères d'acceptation sont exécutables et incluent le critère que les tests couvrent le correctif et le critère qu'aucun changement n'est nécessaire. (confirmée)
- Aucune question n'est ouverte. (script)

### Bug : in-progress

- Le bug était `ready`, et chaque ticket de `depends_on` est `done` ou `in-progress`. (script)

### Bug : blocked

- Le ticket a une question ouverte et bloquante : elle dit ce qui le bloque, et son responsable est celui qui peut la lever. (script)

### Bug : done

- Soit les critères 1 et 2 sont tenus, soit le critère 3 est tenu et sa preuve est enregistrée dans une décision. (confirmée)
- Aucune question n'est ouverte. (script)

### Bug : dropped

- Une décision enregistre pourquoi le ticket est `dropped` (retiré de la feature, ne sera pas corrigé, doublon). (script)
