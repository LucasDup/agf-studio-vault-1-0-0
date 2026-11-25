# Les types d'artefacts

Un artefact est un petit fichier Markdown du vault, qui a un seul agent responsable et n'est écrit que par le skill de ce responsable.
Un type n'existe que si quelqu'un le relit plus tard comme référence ; le reste est un ticket, une modification d'un artefact, une vue calculée ou un compte rendu jetable.
Les templates sont verrouillés : un artefact garde la même structure d'un produit à l'autre.

## Les types d'artefacts livrés

| Type | ID | Responsable | Statuts | Où |
|---|---|---|---|---|
| opportunity : une demande ou un irritant du métier | `opp-<nnn>` | PM | `new`, `exploring`, `validated`, `dropped` (`promoted`, `committed` et `delivered` sont calculés) | `product-knowledge/opportunities/` |
| PRD : finalité, vision, utilisateurs, périmètre (document vivant) | aucun | PM | `draft`, `active` | `product-knowledge/PRD.md` |
| outcome : un changement de comportement ou de perception que le produit peut influencer, et la façon de le lire, sans cible | `out-<nnn>` | PM | `draft`, `active`, `retired` | `product-knowledge/outcomes/` |
| product glossary : les termes du domaine (document vivant) | aucun | PM | `active` | `product-knowledge/GLOSSARY.md` |
| capability : un ensemble cohérent de comportements du produit | `cap-<nom>` | Business Analyst | `draft`, `active`, `retired` | `product-knowledge/capabilities/cap-<nom>/capability.md` |
| requirement : un comportement et ses critères d'acceptation | `req-<nnn>` | Business Analyst | `proposed`, `active`, `retired` | dans le dossier de sa capability |
| journey : les étapes d'un utilisateur, reliées aux capabilities et aux requirements | `jrn-<nnn>` | UX Designer | `draft`, `active`, `retired` | `product-knowledge/journeys/` |
| design : l'apparence du produit, son socle et ses tokens (document vivant) | aucun | UX Designer | `draft`, `active` | `product-knowledge/DESIGN.md` |
| experience : l'index des écrans, les formulations, le comportement des composants, l'accessibilité (document vivant) | aucun | UX Designer | `draft`, `active` | `product-knowledge/experience/EXPERIENCE.md` |
| screen : un écran, ses états, ses éléments et leurs identifiants de test | `sc-<nnn>` | UX Designer | `draft`, `active`, `retired` | `product-knowledge/experience/screens/` |
| architecture : paradigme, repositories, conventions, interfaces (fournies et consommées), pile technique, écarts (document vivant) | aucun | Architect | `draft`, `active` | `product-knowledge/architecture/ARCHITECTURE.md`, les fichiers de description des interfaces consommées dans `product-knowledge/architecture/interfaces/` |
| adr : une décision qui s'impose à tout le produit | `adr-<nnn>` | Architect | `proposed`, `accepted`, `superseded` | `product-knowledge/architecture/decisions/` |
| feature : l'unité de changement (en Jira, une epic) | `ftr-<nnn>` | PM | `draft`, `validated`, `ready`, `in-progress`, `done`, `dropped` | `product-delivery/features/ftr-<nnn>-<slug>/feature.md` |
| story : une tranche de la feature qu'une session peut planifier et finir | `sty-<nnn>` | Business Analyst | `draft`, `ready`, `in-progress`, `blocked`, `done`, `dropped` | dans le dossier de sa feature, ou `product-delivery/backlog/` |
| spike : une question à trancher dans un temps limité | `spk-<nnn>` | Business Analyst | mêmes statuts | idem |
| bug : un comportement qui s'écarte de ce qui est voulu | `bug-<nnn>` | Business Analyst | mêmes statuts | idem |

Les tickets (story, spike, bug) sont écrits par le même skill, `agf-ticket`, et sont d'abord des fichiers du vault, dans l'attente d'un outil de tickets.
Un rôle reçoit sa story, avec son `role` et ses `repositories`, et rien d'autre ; pour s'arrêter devant un humain, il passe la story `blocked` avec une question ouverte et bloquante.
Toute validation, celle du découpage comprise, rend un verdict `excellent`, `bon`, `passable` ou `faible` ; seule l'acceptation de la feature dit `acceptée` ou `refusée`.

Une journey s'ouvre sur son protagoniste : un rôle dans une situation concrète, jamais une personne réelle.
Elle cite les capabilities qu'elle traverse, et une étape peut citer une capability tant qu'aucun requirement n'est écrit.

### Opportunity ou feature

Une opportunity est une demande brute : « on nous demande quelque chose ».
La feature est l'unité de changement : elle dit pourquoi et quel résultat on attend, et peut nommer dans `opportunity` l'opportunity qu'elle livre (`validated` pour passer `ready`) ; elle fixe aussi son enveloppe de temps, `budget_days`, avant `ready`. Les opportunities dont viennent ses requirements sont `promoted` (calculé).

### Évolutions d'interface

Une feature qui crée ou change une interface (une API, un événement, un schéma), fournie ou consommée, le dit dans son tableau « Évolutions d'interface » : l'interface, le fichier et la nature du changement, `compatible` (par défaut) ou `cassant`.
L'Architect écrit le changement dans le dossier `contracts/` de la feature, un fichier par interface, dans le format de l'interface : le fichier entier pour une nouvelle interface, seulement les sections qui changent pour une interface existante.
Le vault ne garde jamais une interface fournie elle-même : le repository reste la référence, et le fichier de la feature n'est plus mis à jour une fois la feature `ready`.
Un changement cassant est une interface entièrement nouvelle, avec une décision qui dit pourquoi un changement compatible n'était pas possible et l'impact pour les consommateurs.
Le Developer, l'UX Designer, le PM et l'Architect confirment chaque évolution avant que la feature soit `ready`, et le découpage en fait la première story : celles qui fournissent ou consomment l'interface en dépendent.
Pas d'interface qui change : la feature écrit « Aucune. ».

### Citer une opération

L'architecture liste ses interfaces dans le tableau « Interfaces » : celles que le produit fournit (`fournie`) et celles qu'il appelle (`consommée`, par exemple GitLab ou GitHub).
Une ligne est un fichier de description, jamais une opération : son canal (API, événement, fichier ou base de données), l'autre application, le sens et la colonne `Spec` (`<emplacement> · <version>`).
`agf-method links interactions` affiche la carte de ces échanges, calculée à chaque appel et jamais stockée dans le vault.
`agf-method links roadmap` affiche de la même façon les cibles du PRD avec leur référence, puis les opportunities par horizon.
Le fichier de description complet (OpenAPI, AsyncAPI) d'une interface consommée est copié, à une version fixée, dans `product-knowledge/architecture/interfaces/` et n'est jamais modifié ; celui d'une interface fournie reste dans son repository.
Dans le tableau d'une feature, la colonne « Fichier » écrit `interfaces/<fichier>` pour cette copie : le contrôle du vault la cherche dans ce dossier de l'architecture, et non dans le `contracts/` de la feature.
Une story, une feature ou une décision cite une opération entre accents graves : `` `gitlab-api#createMergeRequest` `` (l'`operationId`), ou `` `gitlab-api#POST /projects/{id}/merge_requests` `` quand le fichier n'en a pas.
Le contrôle du vault vérifie que l'opération existe dans le fichier ; une capability ou un requirement nomme l'interface seule, jamais une opération.
Demandez la liste des opérations à l'Architect plutôt que de les écrire de mémoire.

### Capability ou requirement

Une capability est un ensemble de comportements du produit (par exemple le paiement) ; un requirement est un de ces comportements.
Le PRD ne liste pas les capabilities et les capabilities ne listent pas leurs requirements : les dossiers sont la liste.
Les non-functional requirements de tout le produit vivent dans `cap-nfr`, y compris un requirement que les sources numérotent comme fonctionnel (« FR-12 ») quand c'est une contrainte de qualité.
Un requirement `proposed` peut citer, dans sa section facultative « Sources », où le comportement voulu est décrit, chaque source avec son étiquette d'origine.
Le lien d'une opportunity vers une capability ou un outcome peut être suivi de `# [origine: <étiquette>]` (aucune commande ne la lit encore), et le périmètre du PRD d'un produit existant sépare « Livré » et « Visé ».

## Les ID

- Forme `<trigramme>-<nnn>` en minuscules (`opp-012`, `req-245`), numérotée par type sur tout le vault : le plus grand numéro existant plus un, attribué par une commande, jamais à la main.
- Un ID ne change jamais, et un fichier n'est jamais supprimé, seulement retiré.
- Un fichier s'appelle `<id>-<slug>.md`, le slug étant tiré du titre en ASCII minuscule.
  Les liens utilisent les ID, jamais les chemins : on peut renommer un fichier librement.
- Dans un fichier : `` `gitlab-api#createMergeRequest` `` (une opération d'une interface de l'architecture, voir « Citer une opération »), `req-245#ac2` (critère d'acceptation), `jrn-004#s3` (étape), `adr-<nnn>` (décision d'architecture), `sc-006` (écran) et `sc-006#st4` (état d'un écran, dont le numéro est propre à l'écran).
- Un repository n'a pas de numéro : son ID est le nom déclaré dans `agf-method/config.toml` (`factura-api`).

## Les liens

Un lien est écrit une seule fois, du côté qui dépend de l'autre.
Les liens inverses (les requirements d'une capability, les opportunities d'une feature) sont calculés à la lecture par une commande ; la vue d'ensemble des capabilities s'affiche à la demande.
Un lien vers du code s'écrit `<repository>:<chemin>` (voir `code.md`).

## Les statuts

- **`proposed`** (requirement) : le comportement est voulu mais pas encore livré.
  Un requirement qui décrit le comportement actuel est écrit `active`, avec sa provenance, à tout moment ; une provenance vérifiée (`direct-observation` ou `document`) l'active aussi quand une personne la confirme.
- **`proposed`**, **`accepted`**, **`superseded`** (adr) : une décision proposée est relue puis `accepted` ; elle n'est plus modifiée, et c'est l'adr qui la remplace qui la fait passer `superseded` quand il est `accepted`.
- **`draft`** : statut de départ d'un brouillon (capability, feature, ticket, journey…), pas encore relu.
- **`proposed`** : statut de départ d'un requirement ou d'un adr, proposé et pas encore en vigueur.
- **`new`** : statut de départ d'une opportunity, notée et pas encore explorée.
- **`active`** : en vigueur ; c'est aussi le statut de départ du product glossary, en vigueur dès sa création.
- **`retired`**, **`dropped`** : états finaux ; pour revenir en arrière, on crée un nouvel artefact qui cite l'ancien.
- **`blocked`** (ticket) : le ticket attend la levée d'un blocage.
- Le PRD ne peut pas devenir `active` tant qu'une question bloquante est ouverte.
- Un outcome est recommandé, jamais bloquant : le PRD devient `active` sans lui ; ses cibles sont les lignes du tableau `## Outcomes` du PRD, dont le responsable produit choisit le rôle (`north star`, `entrée` ou `garde-fou`) ; `agf-method check` avertit quand une `north star` manque ou est double, quand il n'y a pas de `garde-fou`, ou quand le titre ou la version d'indicateur d'une ligne n'est plus celui de l'outcome.

## Une page par famille

Pour comprendre un statut en mots simples (ce qu'il veut dire, qui le fait passer, ce qui le déclenche), ouvrez la page de la famille :

- `statuts-besoin.md` : opportunity, outcome, PRD, product glossary ;
- `statuts-specification.md` : capability, requirement, journey ;
- `statuts-conception.md` : design, experience, screen, architecture, ADR ;
- `statuts-livraison.md` : feature, story, spike, bug ;
- `liens-artefacts.md` : comment les artefacts sont reliés.

## Les gates

Ce que certaines équipes appellent la DoR et la DoD sont les gates `ready` et `done`.
Les gates de chaque statut de chaque type d'artefact sont dans `cycles-de-vie.md`, page générée à partir des définitions des types.

## Les prérequis des tickets

Un ticket écrit dans `depends_on` les tickets qui doivent être faits avant lui ; le lien est stocké du côté qui attend.
« Quels tickets peuvent démarrer ? » : ceux qui sont `ready` et dont les prérequis sont `done` ou `in-progress`.
Le PM ou l'analyste change les statuts sur demande ; il n'y a ni estimation ni affectation avant l'outil de tickets.

## Les documents vivants

Le PRD, le product glossary, le design, l'experience et l'architecture n'ont pas d'ID et sont mis à jour dans le temps, un seul par produit.
Ils n'ont pas d'état `proposed` : ce qui est merged est en vigueur.
Seul le skill du responsable les écrit (PM pour le PRD et le product glossary, UX Designer pour le design et l'experience, Architect pour l'architecture).
L'experience n'a pas de journeys : elle cite les journeys par leur ID.
L'architecture et l'experience sont des dossiers : chaque décision (`adr`) et chaque écran (`screen`) est un fichier à part, avec son propre cycle de vie, à côté du document vivant ; les repositories et les interfaces sont des tableaux de l'architecture.
Une décision `accepted` n'est jamais modifiée : un changement est un nouvel adr qui remplace l'ancien (`supersedes`), et l'écart entre le code et une décision se note dans le tableau « Écarts du code » de l'architecture.
Le design reste un seul fichier à la racine de `product-knowledge/`.
Une merge request qui les touche est approuvée par une personne qui tient le rôle du responsable ; c'est une convention d'équipe, aucun fichier `CODEOWNERS` n'est écrit.
Un changement voyage avec la merge request de la feature qui l'a causé, ou dans sa propre petite merge request quand il n'y a pas de feature (voir `git.md`).
Un terme renommé dans le product glossary garde l'ancien mot dans « À éviter ».
Le product glossary peut aussi porter un modèle conceptuel, un diagramme sans attribut dont chaque entité est un terme du glossaire ; `agf-method check` avertit d'une entité qui n'est le nom d'aucun terme.

## Décisions et questions ouvertes

Les décisions et les questions ouvertes sont des entrées dans les sections « Décisions » et « Questions ouvertes » de l'artefact concerné ; on les demande au skill de l'artefact, qui les écrit par une commande (jamais à la main).

- **Noter une décision** : une phrase, sa raison, les alternatives écartées si utile, qui a décidé (un rôle).
  Elle reçoit un ID local (`d3`, cité `prd#d3` ou `req-245#d1`).
- **Remplacer une décision** : on ne modifie ni ne supprime jamais une décision ; on en note une nouvelle qui indique laquelle elle remplace.
  L'ancienne reste lisible et est considérée remplacée.
- **Une question** est `open`, `answered` (elle pointe la décision qui répond), `dropped` (avec la raison) ou `moved`.
  Son texte ne change pas.
- Une question ouverte et bloquante arrête l'artefact où elle se trouve (le PRD ne devient pas `active`) ; elle ne bloque que celui-là.

## Preuves et origines

Les cinq étiquettes d'origine, quand les choisir, la règle d'une hypothèse et la façon de citer une source sont dans `origines.md`.
