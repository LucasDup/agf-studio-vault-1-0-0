# Glossaire de la méthode

The method's French glossary (REQ-02.16), built in design step 6 from the artefact templates, `knowledge/artefacts/conventions.md` and the pilots' words (`tests/e2e/golden-path/user-meeting-extract.md`, sections 7 and 8).
Model-facing: the frame is English; the terms are the English names of the method (D90, D92) and its French method words.

**Build note.** This file ships as `agf-method/method-terms.md`, replaced on update; every shipped skill loads it through its shipped `persistent_facts` entry `file:{project-root}/agf-method/method-terms.md` (`knowledge/vault-layout.md`; `knowledge/attributes/skill_attributes.toml`; design step 11).
It stays under `knowledge/` until the build.
The scaffolding skill (`agf-scaffold`) points new user skills to it (REQ-13.9).

It is not the product glossary: `product-knowledge/GLOSSARY.md` holds the product's domain terms (REQ-07.12).
Each skill's instructions read the product glossary when it exists; it is not a `persistent_facts` entry, because a new vault has none until the PRD skill writes it, and a `file:` entry that does not resolve is invalid (REQ-02.13).
When both apply, the product glossary wins for domain words and this file for method words.

## Règle

Every skill applies this rule (REQ-02.15, D90, D92).

- Write in French everything the user reads: conversations, artefacts, messages, questions, menus, summaries and HTML pages, the method's own words included (« Les mots français de la méthode »).
  Keep in English what only the model or a script reads: instructions, keys, machine values, file, folder and skill names.
- What an agent says to the user (answers, offers, menus, « Prochaine étape ») names an artefact type by the « Dit à l'utilisateur » column of « Types d'artefacts » (D125): « exigence » for a requirement, « fonctionnalité » for a capability, « opportunité » for an opportunity, « parcours utilisateur » for a journey, « brief produit » for the PRD, never the English name; the English name follows in parentheses at the first mention of a conversation (« une exigence (requirement) »), for a user who knows it.
  Templates, artefact headings, frontmatter, statuses and IDs keep the English names (the « Terme » column), and a word of the « Dit à l'utilisateur » column is refused there.
- Keep in English the names of artefact types, skills and agents, and technical terms, with their compounds and the git and authentication vocabulary (« une opportunity », « un requirement », « le vault », « un template », « le setup »).
- Use the term in the « Terme » column, every time, for that concept.
  The words in « À éviter » are understood when a user says them, and never written: answer with the term.
  A skill's description may quote them as trigger phrases, after « Utiliser quand ».
- Statuses are their English values, in files and in sentences (« la story est `ready` »).
- Plurals are English (requirements, capabilities, opportunities, stories); the gender is the one set in the tables.
- Name a skill by its name without `agf-`, hyphens as spaces (« le skill party mode »), never by a paraphrase of its domain (« le skill des capacités »): name the skill, say what it will do, or say « le skill approprié ».
  A menu entry stays a French action (« Démarrer un produit »).
- IDs, frontmatter values, keys and file names stay as they are (`ftr-002`, `in-progress`).
- The product glossary wins for the product's domain words (an OAuth « jeton » in the product's own text stays).
- Name people by role and organisation, never by name.
- Typography: French quotation marks « … », a space before `:`, `;`, `?` and `!`, dates as `AAAA-MM-JJ`, one sentence per line in artefacts.
- When a needed term is missing here or in the product glossary, use the plainest French word, keep it for the whole artefact, and propose it for the glossary.

## Types d'artefacts

Gender in the term; the trigram of each type is in `knowledge/vault-layout.md`.

| Concept | Terme | À éviter | Note | Dit à l'utilisateur |
|---|---|---|---|---|
| `opportunity` | une opportunity | besoin métier, sujet, idée, évolution, EDB | An opportunity holds one or more **demandes** around one need. Users rarely say « opportunité »: they say « besoin métier », « demande », « évolution ». | une opportunité |
| `prd` | un PRD | cahier des charges, brief, product brief | One living PRD per product. | un brief produit |
| `outcome` | un outcome | KPI, métrique, résultat clé, OKR, étoile polaire | A change in the behaviour or perception of a segment that the product can influence; its « Indicateur » is the section that says how it is read, in versions. The north star is the outcome whose row of the PRD's `## Outcomes` table has the Rôle `north star` (the other Rôle values are `entrée` and `garde-fou`); recommended, never blocking. An OKR is broader: its key result maps to an outcome's target. | un résultat visé |
| `glossary` | un product glossary | glossaire produit, dictionnaire, glossaire de données | Not this file, which is the « glossaire de la méthode ». | un glossaire du produit |
| `capability` | une capability ; un squelette de capability | capacité, domaine fonctionnel, module, coquille | A squelette holds only its intent and scope. `cap-nfr` is « les non-functional requirements du produit ». | une fonctionnalité |
| `requirement` | un requirement ; functional requirement, non-functional requirement | spécification, spec, règle de gestion, règle métier, besoin | A business rule (« règle de gestion ») is written as a requirement. | une exigence |
| `journey` | une journey | parcours, use case, cas d'usage | A step is an « étape ». | un parcours utilisateur |
| `architecture` | une architecture | dossier d'architecture, DAT | One living architecture per product, in a folder (`architecture/`) with its decisions, its repositories and its free documents. | idem |
| `adr` (`adr-<nnn>`) | un ADR | | One file per decision (D111), `proposed`, `accepted` or `superseded`; never edited once `accepted`, a change is a new adr that supersedes it. | une décision d'architecture |
| `design` | un design | charte graphique, maquette, UI kit | One living design per product: how it looks. A « maquette » is a mock-up, evidence for the design, not the artefact. | idem |
| design token | un token ; token de design | jeton, variable de design | A row of the design's tables, cited by name (`couleur-retard`). | idem |
| `experience` | une experience | spécifications UX, ergonomie | One living experience per product: how it behaves across its screens, in a folder (`experience/`). Its flows stay in the journeys. | une expérience |
| `screen` (`sc-<nnn>`) | un écran | surface, wireframe | One file per screen (D111): role, access, states (`st<n>`, local to the screen), test IDs. Cited `sc-006` and `sc-006#st4`. | idem |
| `feature` | une feature | epic, spec, évolution | « fonctionnalité » is the spoken name of a capability (D125), never of a feature. | idem |
| `story` | une story | US, user story, récit | | idem |
| `spike` | un spike | étude, POC | | idem |
| `bug` | un bug | anomalie, défaut, incident | An « incident » is a production event, not a ticket. | idem |
| story, spike or bug | un ticket | carte, item, tâche | | idem |

The living documents are the PRD, the product glossary, the architecture, the design and the experience, in uppercase files (D91).

## Statuts

Statuses are written as their English values, in files and in sentences (« la story est `ready` »); a sentence agrees the article, not the value.

| Valeur | Types |
|---|---|
| `new` | opportunity |
| `exploring` | opportunity |
| `promoted` | opportunity (computed, never written) |
| `committed` | opportunity (computed, never written: a feature that names it is `ready` or `in-progress`) |
| `delivered` | opportunity (computed, never written: every feature that names it and is not `dropped` is `done`) |
| `draft` | prd, outcome, capability, journey, screen, architecture, design, experience, feature, tickets |
| `validated` | feature, opportunity |
| `ready` | feature, tickets |
| `in-progress` | feature, tickets |
| `blocked` | tickets |
| `done` | feature, tickets |
| `proposed` | requirement, adr |
| `accepted` | adr |
| `superseded` | adr (set by the script when the adr that supersedes it is accepted) |
| `active` | prd, outcome, product glossary, capability, requirement, journey, screen, architecture, design, experience |
| `retired` | outcome, capability, requirement, journey, screen |
| `dropped` | opportunity, feature, tickets |

Question states (REQ-16.7) are `open`, `answered`, `dropped` and `moved`; the reasons of a history entry add `replaced`, `corrected` and `kept` (G-086).

## Agents

| Agent | Titre | À éviter |
|---|---|---|
| `agf-super-agent` | Supervisor | superviseur, hub, assistant, chef d'orchestre |
| `agf-pm` | Product Manager ; PM | chef de produit |
| `agf-analyst` | Business Analyst | analyste métier, analyste fonctionnel |
| `agf-ux-designer` | UX Designer | designer UX, ergonome |
| `agf-architect` | Architect | architecte, architecte solution |
| `agf-dev` | Developer | développeur, dev |

« responsable » is the owner of an artefact type (« Le PM est responsable des features ») and « agent d'accueil » the user's selected agent, to which the voice comes back after a skill; both stay French, and « propriétaire », « owner » and « agent par défaut » are avoided.
Users who call themselves PO are served by the PM: « PO » is understood.
A person's role in an entry (« Posée par », « Responsable », « Décidé par », a requester) is written the way the team says it (« responsable produit », « PO », « analyste », « tech lead »): the words to avoid above do not apply to it (the lint skips a line that names one of these fields); anywhere else the agent's title is written (« le Developer », « l'Architect »).

## Skills

A skill is named by its name without `agf-`, hyphens as spaces: « le skill party mode ».
The act keeps its French word: « découpage » for a breakdown, « revue » for a review.

| Skill | Nom | À éviter | Note |
|---|---|---|---|
| `agf-next-opportunity` | next opportunity | prochaine opportunité, backlog, priorisation | |
| `agf-breakdown` | breakdown | slicing | |
| `agf-brainstorming` | brainstorming | idéation | |
| `agf-forge` | forge | mise à l'épreuve d'une idée, stress-test | |
| `agf-elicitation` | elicitation | approfondissement, élicitation | |
| `agf-party-mode` | party mode | table ronde, panel | |
| `agf-review` | review | relecture | |
| `agf-onboarding` | onboarding | reprise d'un produit existant, rétrodoc | |
| `agf-setup` | setup | | « installation » is understood and not checked: it is an ordinary noun (« l'installation de l'agent »). |
| `agf-customize` | customize | personnalisation, customisation, override | |
| `agf-scaffold` | scaffold | création d'un skill ou d'un agent, scaffolding | |
| `agf-feedback` | feedback | avis | « retour » is understood and not checked: it is an ordinary noun (« le retour à l'agent d'accueil »). |
| `agf-inbox` | inbox | boîte de dépôt | |
| `agf-git` | git | | |
| `agf-help` | help | | « aide » is understood and not checked: it is an ordinary noun. |

## Termes techniques

| Concept | Terme | À éviter | Note |
|---|---|---|---|
| vault | le vault | référentiel produit, coffre, base produit, dépôt | A repository is a git repository, never the vault. |
| gate | la gate | condition de passage, ligne de porte, porte de passage, une porte, les portes | « DoR » and « DoD » are understood: they are the `ready` and `done` gates. « porte » alone is the verb « porter » (« porte sur »), so only the noun phrases are checked. |
| template | un template | modèle, gabarit | |
| conceptual model | le modèle conceptuel ; modèle conceptuel | | The product glossary's own diagram of terms (REQ-07.30), not a template: « modèle » alone avoided for a template does not apply to it. |
| checklist | une checklist | liste de contrôle | |
| external mode | le mode external | mode intégré, mode embarqué, mode externe, mode séparé | External: the vault is its own repository (D119). |
| package | le package | paquet, kit | |
| setup, update | le setup ; une update | upgrade | « installation » and « mise à jour » are understood and not checked: they are ordinary nouns (« la mise à jour d'un artefact »). |
| repository, declared repository | un repository | dépôt, dépôt de code, repo, référentiel | The teams say « repository », never « dépôt de code ». Its row in the architecture's « Repositories » table (D112) says what it holds, under the name the config declares, and the role `acceptance` marks the acceptance repository. |
| interface (provided, consumed) | une interface ; fournie, consommée | contrat (for the catalogue's rows), API (when the kind is not an API), service | An external or internal boundary the product serves or calls; the architecture's « Interfaces » table lists them. |
| OpenAPI file | un fichier de description | fichier OpenAPI, fichier de spécification | The file that describes an interface's operations; the `Spec` column of the architecture's « Interfaces » table keeps its name, a technical key. |
| operation | une opération | endpoint, route, ressource (for an operationId) | The thing an interface exposes, cited `<interface>#<operationId>`. |
| git | branch ; commit ; merge ; merge request ; MR ; push ; git conflict | branche, fusion, demande de fusion, pull request, conflit git, conflit de merge | |
| logs | usage log ; session log | journal, journal d'usage, journal de session, memlog, télémétrie | |
| session | la session | session de travail | |
| snapshot | un snapshot | instantané | |
| code graph | le code graph | graphe de code, index de code | Deferred to v1 (CAP-15); in v0, skills read the code with Copilot's tools. |
| authentication | token ; personal access token ; login ; credentials | jeton, token d'accès personnel, identifiants | Never « jeton », including for the model's token counts. |
| other | script ; frontmatter ; ID ; configuration | paramétrage, settings | |

The supervisor's answer from the vault is a « réponse du vault », with « non documenté » when the vault does not cover it.
« Neurones » stays the company wiki's name (Confluence is avoided), and « espace Neurones » a page and its child pages; the reader script keeps its file name `fetch_confluence.py`.

## Les mots français de la méthode

| Concept | Terme | À éviter | Note |
|---|---|---|---|
| agf-method | la méthode | BMAD, le framework | |
| `product-knowledge/` | connaissance produit | | Folder name stays English. |
| `product-delivery/` | suivi de livraison | delivery | Folder name stays English. |
| artefact | artefact | livrable, doc | |
| living document | document vivant | document de référence | PRD, product glossary, architecture, design, experience. |
| link between artefacts | lien | relation | |
| decision entry (`d<n>`) | décision | arbitrage | Fields: Raison, Alternatives écartées, Remplace, À revoir le, Décidé par. |
| open question entry (`q<n>`) | question ouverte ; bloquante | point ouvert, TBD | Fields: Posée par, Responsable, Bloquante, À revoir le. |
| evidence | preuve | justificatif | |
| origin of evidence | origine | | Tags: `[déclaré]`, `[document]`, `[mesure]`, `[observé]`, `[hypothèse]`. |
| assumption | hypothèse | supposition | An inferred fact, tagged `[hypothèse]`. |
| requirement written from existing behaviour | provenance | | |
| acceptance criterion (`ac<n>`) | critère d'acceptation | critère de validation, AC | |
| feature's « done when » checks | terminé quand | definition of done | |
| expected outcome | résultat attendu | bénéfice | |
| scope | périmètre ; dans le périmètre ; hors périmètre | scope, MVP | |
| constraint | contrainte | | |
| guardrail outcome | garde-fou | contre-indicateur | Plural: garde-fous. A Rôle value of the PRD's `## Outcomes` table. |
| baseline, target, target date | référence ; cible ; date cible | baseline | |
| what optimising an indicator could degrade | points d'attention | effets pervers | A section of the outcome. |
| the way an indicator should move | direction souhaitée | sens d'amélioration | `hausse` or `baisse`, a column of the outcome's `Indicateur` table. |
| request inside an opportunity | demande | requête | |
| requester | demandeur | sponsor | Written as role and organisation. |
| deadline of a request | échéance | deadline, date limite | Urgency is computed, never written. |
| horizon of an opportunity | un horizon ; `now`, `next`, `later` | | The PM's decision on when to look at an opportunity, a field of its own and never a status; « pas maintenant » is `later`. The version a team aims at is the « échéance déclarée », not the horizon. |
| next opportunity ranking | classement | priorisation, WSJF, score | |
| breakdown | découpage | slicing, décomposition | |
| coverage check | contrôle de couverture | traçabilité | |
| prerequisite between tickets (`depends_on`) | prérequis | dépendance, bloqueur | |
| review | revue | audit | |
| finding | constat | finding, remarque | |
| validation | validation | | The verdict is recorded as a decision. |
| acceptance verdict (D76) | verdict ; accepté ; refusé | | |
| consistency check | contrôle de cohérence | lint | |
| results of the consistency check in a report | erreurs dans les contrôles ; avertissements ; informations | alerte, alertes aux contrôles, alertes de contrôle | Say « erreurs dans les contrôles » for the errors of a report, and « aucune erreur dans les contrôles » for a clean check, never « alerte ». |
| working mode, fast path (a skill that offers two) | mode autonome | voie rapide, mode rapide | The agent batches the gaps into one or two questions, drafts everything and tags the inferences `[hypothèse]`. |
| working mode, coaching path | mode guidé | accompagnement, voie accompagnée, mode accompagné | The agent walks the sections with the person, with open questions. |
| history file (`product-delivery/history/`) | historique | | |
| what the inbox skill writes beside a document | résumé | | |
| change to a feature's interface (REQ-07.28) | évolution d'interface | | |
| headless run (D69) | exécution headless | | As credited in entries. |
| company knowledge (the default: the enterprise constraints) | connaissances d'entreprise | référentiel d'entreprise, base de connaissances, doctrines | « doctrines », « socles », « cadre d'archi » are understood when pilots say them; the shipped corpus is « les contraintes d'entreprise ». |
| a rule of the company knowledge an artefact relies on | contrainte d'entreprise ; standard hérité | norme, règle d'entreprise | Cited as `ck:<id>` with its version. |
| a standard's version, as pinned | version épinglée | hash, révision | Shown in the architecture's « Standards hérités » table. |
| code reference `<repo>:<path>` | référence de code | | |
| shipped defaults / `custom/` | couche entreprise ; couche produit | surcharge | « personnaliser » for the act. |
| pseudonymised author | auteur pseudonymisé | anonyme | It is pseudonymisation, not anonymisation. |

## Revues

A review lens is a « revue », except the edge case lens, a « chasse aux cas limites ».

| Lens | Terme | À éviter |
|---|---|---|
| adversarial | revue critique | angle de revue, lentille, lens |
| edge case | chasse aux cas limites | revue cas limites |
| structure | revue structure | |
| prose | revue rédaction | |

## Termes gardés en anglais

PRD, outcome, opportunity, capability, requirement, journey, experience, feature, story, spike, bug, ticket, agent, skill, workflow, vault, template, checklist, setup, update, repository, branch, commit, merge request (MR), token, logs, Mermaid, GitLab, Copilot, back end, front end.
Everything else in this file is French.
