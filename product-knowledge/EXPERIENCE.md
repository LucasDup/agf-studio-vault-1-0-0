---
type: experience
title: Experience d'agf-studio
status: draft
template_version: 4
---

# Experience d'agf-studio

## Fondations

- **Support :** application web `[document]` (`product-knowledge/PRD.md`, Finalité), lue sur le navigateur d'un poste de travail `[hypothèse]` (`experience#q25`) ; interface en français, langue de page `fr` `[document]` (`inbox/design-system-agentic-factory.md`, section Locale ; `cap-nfr`).
- **Socle :** voir `design` (Marque et style).

| Standard | Version | S'applique à |
|---|---|---|
| `ck:6-developpement-frontend-angular` | `7599d1c` | Framework Angular du front ; son design system obligatoire est écarté par exception (`design#d1`) |
| `ck:7-securite#7-5-securite-frontend-typescript` | `43cd2ce` | Rendu du corps d'un artefact : jamais de HTML injecté tel quel, contenu assaini avant affichage (« Prévention XSS ») |

Accessibilité, RGAA et ton des messages : non documenté dans les contraintes d'entreprise.

## Architecture de l'information

| ID | Écran | Accès depuis | Rôle | Journeys |
|---|---|---|---|---|
| sc1 | Choix du vault | L'ouverture de l'application | Choisir le vault à ouvrir parmi les vaults configurés | jrn-007, jrn-009, jrn-010 |
| sc2 | Accueil du vault | Un vault choisi dans sc1 ; la navigation du vault `[hypothèse]` | Lire l'aperçu : ce qui existe, ce qui est en cours, ce qui est prévu, par type et par statut | jrn-007, jrn-009, jrn-010 |
| sc3 | Liste des artefacts | Sous l'aperçu de sc2 `[hypothèse]` | Parcourir les artefacts par type, titre et statut, et en ouvrir un | jrn-007, jrn-008, jrn-009 |
| sc4 | Page d'un artefact | Une ligne de sc3, un point de sc5 ou de sc8, ou son adresse | Lire le frontmatter en tags et en pastille de statut, le corps rendu et le chemin du fichier source | jrn-007, jrn-008, jrn-009 |
| sc5 | Panneau latéral d'un artefact | À côté de la page d'un artefact (sc4) | Voir les liens sortants et entrants et le graphe local | jrn-007, jrn-008 |
| sc6 | Historique d'un artefact | La page d'un artefact (sc4) | Lire les modifications avec leur date et leur auteur, et le diff en ligne entre deux versions | jrn-008 |
| sc7 | Journal des décisions | La navigation du vault `[hypothèse]` | Lire les décisions remplacées et les questions closes du vault, du plus récent au plus ancien | jrn-008 |
| sc8 | Graphe global | La navigation du vault `[hypothèse]` | Parcourir tous les artefacts du vault et en ouvrir un | jrn-009 |
| sc9 | Repositories liés | La navigation du vault `[hypothèse]` | Lire les repositories que le vault déclare, avec leur remote et leur branch | jrn-010 |
| sc10 | Discussion avec le super agent | La page d'un artefact (sc4) | Discuter à côté de l'artefact ; plus tard (`req-029`) | — |

- Le vault s'ouvre sur sc2 ; la navigation du vault, présente sur tous ses écrans, mène à sc2, sc7, sc8 et sc9 (`experience#q14`).
- sc5 et sc10 se posent à côté de sc4 et ne la remplacent pas (`req-022`, `req-029#ac1`) ; sc6 la remplace, avec un retour à l'artefact.
- Aucun écran ne modifie un artefact : agf-studio est une vue en lecture (`product-knowledge/PRD.md`, Périmètre).
- Aucune journey n'atteint sc10 ; il reste dans l'experience pour `req-029` (`experience#q24`).

## Ton et formulations

Voix du design system : simple, factuelle, sûre d'elle ; phrase en minuscules sauf le premier mot ; pas d'émoji ni de formule d'enthousiasme `[document]` (`inbox/design-system-agentic-factory.md`, section Content fundamentals).
Aucun mot de git ni de markdown dans l'interface ; un résumé avant le détail ; chaque élément montre sa source `[document]` (`inbox/prd-suggestion.md`, section 7, brouillon d'un autre kit).

| À écrire | À ne pas écrire |
|---|---|
| « Le vault « vault-c » ne s'ouvre pas. » `[hypothèse]` (`req-028#ac3`) | « Erreur », un code, ou les artefacts d'un autre vault à la place |
| « Ce vault ne contient aucun artefact. » (`req-015#ac3`) | Une liste vide sans phrase |
| « Aucun artefact ne porte l'identifiant » suivi de l'identifiant demandé (`req-016#ac2`) | « 404 » ou une page vide |
| L'ID du lien suivi du mot « introuvable » (`req-020#ac3`) | Masquer le lien ou l'afficher comme s'il se résolvait |
| « Cet artefact n'a aucun lien sortant. » (`req-020#ac2`) ; « Aucun artefact ne pointe vers celui-ci. » (`req-021#ac3`) | « Aucun résultat » |
| « Aucune modification n'est enregistrée pour cet artefact. » (`req-024#ac3`) | « Aucun commit », « historique git vide » |
| « Aucune différence entre ces deux versions. » (`req-025#ac3`) | Un écran sans changement et sans phrase |
| « Le journal des décisions est vide. » (`req-026#ac4`) | Le terme de la chaîne de preuve que le product glossary donne à éviter pour le journal des décisions |
| « Aucun repository n'est lié à ce vault. » (`req-027#ac2`) | Une liste vide sans phrase |
| « Fichier source : » suivi du chemin en `code` (`req-019`) | Un chemin sans libellé, ou aucun chemin |
| « Changements entre le 08/10/2026 et le 15/10/2026 » `[hypothèse]` | Un mot ou un signe de git, dont `@@`, `+++` et `---` (`req-025#ac2`) |
| « Super agent » | Un des synonymes que le product glossary donne à éviter pour le super agent |

## Comportement des composants

| Composant | Où | Règles de comportement |
|---|---|---|
| Pastille de statut | sc2, sc3, sc4, sc5 | Lecture seule ; le mot du statut est toujours écrit ; son nom accessible dit « Statut : » suivi du mot ; le même statut a la même pastille quel que soit le type (`req-017#ac3`) |
| Tag de frontmatter | sc4 | Un tag pour le type et un par ID d'un champ de lien (`req-017#ac1`, `req-017#ac2`) ; un tag ne s'ouvre pas tant que `jrn-007#q1` est ouvert `[hypothèse]` ; aucune ligne `clé: valeur` ni `---` n'est visible |
| Ligne d'artefact | sc3 | Un clic ou Entrée ouvre la page de l'artefact (`req-016#ac1`) ; l'ordre est celui du vault tant que `experience#q16` est ouvert `[hypothèse]` |
| Tuile d'indicateur | sc2 | Lecture seule ; un type par tuile, avec son compte ; l'aperçu n'a pas de requirement écrit (`experience#q15`) |
| Panneau latéral | sc4 | À côté de l'artefact, sans le masquer ; il porte la liste des liens sortants, celle des liens entrants et le graphe local (`req-020`, `req-021`, `req-022`) ; les listes précèdent le graphe |
| Nœud et lien du graphe | sc5, sc8 | Un clic ou Entrée sur un nœud ouvre la page de l'artefact (`req-022#ac2`, `req-023#ac3`) ; un nœud se focalise au clavier ; le graphe local montre l'artefact et ses voisins directs, dans le sens des liens (`req-022#ac1`) |
| Diff en ligne | sc6 | Lecture seule ; se déduit de deux versions choisies dans l'historique (`req-025`, `experience#q18`) ; chaque passage ajouté ou retiré est annoncé comme tel au lecteur d'écran |
| Frise des modifications et des décisions | sc6, sc7 | La plus récente d'abord (`req-024#ac1`, `req-026#ac2`) ; une entrée remplacée montre celle qui la remplace (`req-026#ac1`) ; une question close montre son état (`req-026#ac3`) |
| Message d'état | sc1 à sc9 | Dit ce qui se passe en une phrase, avec une sortie : retour à la liste ou choix d'un autre vault ; annoncé poliment au lecteur d'écran `[hypothèse]` |
| Rendu du markdown | sc4 | Rend le corps de l'artefact ; assainit le contenu avant affichage (`ck:7-securite#7-5-securite-frontend-typescript`) ; l'artefact affiché montre le chemin de son fichier source (`req-019`) |
| Ligne de repository lié | sc9 | Lecture seule : nom, remote et branch (`req-027#ac1`) ; relue à chaque ouverture (`req-027#ac3`) |

## États

| ID | Écran | État | Traitement |
|---|---|---|---|
| st1 | sc1 | Chargement des vaults | Message d'état « Chargement… » à la place de la liste `[hypothèse]` |
| st2 | sc1 | Aucun vault configuré | Message d'état sans vault à ouvrir ; aucun requirement ne le décrit (`experience#q15`) |
| st3 | sc1 | Un vault choisi ne s'ouvre pas | Message d'état qui nomme le vault, sans artefact d'un autre vault ; les autres vaults restent proposés (`req-028#ac3`) |
| st4 | sc2 | Chargement | Message d'état « Chargement… » à la place de l'aperçu `[hypothèse]` |
| st5 | sc2, sc3 | Vault sans artefact | Message d'état « Ce vault ne contient aucun artefact. » ; les tuiles et la liste n'ont rien à montrer (`req-015#ac3`) |
| st6 | sc4 | Chargement | Message d'état « Chargement… » à la place du corps `[hypothèse]` |
| st7 | sc4 | Artefact introuvable | Message d'état qui nomme l'identifiant, avec un retour à la liste ; aucune page vide (`req-016#ac2`) |
| st8 | sc5 | Aucun lien sortant | La phrase « Cet artefact n'a aucun lien sortant. » (`req-020#ac2`) |
| st9 | sc5 | Aucun lien entrant | La phrase « Aucun artefact ne pointe vers celui-ci. » (`req-021#ac3`) |
| st10 | sc5 | Lien vers un ID absent du vault | L'ID s'affiche marqué « introuvable », à côté des liens qui se résolvent (`req-020#ac3`) |
| st11 | sc5 | Artefact sans lien | Le graphe local montre un seul point, l'artefact lui-même (`req-022#ac3`) |
| st12 | sc6 | Aucune modification enregistrée | Message d'état « Aucune modification n'est enregistrée pour cet artefact. », avec un retour à l'artefact (`req-024#ac3`) |
| st13 | sc6 | Deux versions identiques | La phrase « Aucune différence entre ces deux versions. » (`req-025#ac3`) |
| st14 | sc6 | Historique illisible | Message d'état sans modification ni diff ; la méthode n'a pas de script pour l'historique d'un fichier (`cap-historique#q1`, `experience#q15`) |
| st15 | sc7 | Journal vide | Message d'état « Le journal des décisions est vide. » (`req-026#ac4`) |
| st16 | sc8 | Vault sans lien | Un point par artefact, isolés, et aucun trait (`req-023#ac2`) |
| st17 | sc8 | Lien vers un ID absent du vault | Non décrit par les sources (`jrn-009#q1`) |
| st18 | sc9 | Aucun repository lié | Message d'état « Aucun repository n'est lié à ce vault. » (`req-027#ac2`) |
| st19 | sc1 à sc9 | Chargement ou lecture en échec, hors cas ci-dessus | Non décrit par les sources (`experience#q15`) |

## Identifiants de test

| Écran | Élément | data-testid |
|---|---|---|
| sc1 | Liste des vaults configurés | `vault-picker-list` |
| sc1 | Un vault de la liste | `vault-picker-item` |
| sc1 | Message d'un vault qui ne s'ouvre pas | `vault-picker-error-message` |
| sc2 | Aperçu du vault | `vault-home-overview` |
| sc2 | Tuile d'indicateur d'un type | `vault-home-count-tile` |
| sc3 | Liste des artefacts | `artifact-list-items` |
| sc3 | Ligne d'artefact | `artifact-list-row` |
| sc3 | Type d'une ligne | `artifact-list-row-type` |
| sc3 | Titre d'une ligne | `artifact-list-row-title` |
| sc3 | Pastille de statut d'une ligne | `artifact-list-row-status` |
| sc3 | Message d'un vault sans artefact | `artifact-list-empty-message` |
| sc4 | Titre de l'artefact | `artifact-page-title` |
| sc4 | Pastille de statut de l'artefact | `artifact-page-status-badge` |
| sc4 | Tag de frontmatter | `artifact-page-tag` |
| sc4 | Corps rendu | `artifact-page-body` |
| sc4 | Chemin du fichier source | `artifact-page-source-path` |
| sc4 | Lien vers l'historique | `artifact-page-history-link` |
| sc4 | Message d'artefact introuvable | `artifact-page-not-found-message` |
| sc5 | Liste des liens sortants | `artifact-links-outgoing` |
| sc5 | Liste des liens entrants | `artifact-links-incoming` |
| sc5 | Lien marqué introuvable | `artifact-links-missing-link` |
| sc5 | Message d'absence de lien sortant | `artifact-links-outgoing-empty-message` |
| sc5 | Message d'absence de lien entrant | `artifact-links-incoming-empty-message` |
| sc5 | Graphe local | `artifact-local-graph` |
| sc5 | Nœud du graphe local | `artifact-local-graph-node` |
| sc6 | Liste des modifications | `artifact-history-list` |
| sc6 | Une modification | `artifact-history-entry` |
| sc6 | Date d'une modification | `artifact-history-entry-date` |
| sc6 | Auteur d'une modification | `artifact-history-entry-author` |
| sc6 | Message d'absence de modification | `artifact-history-empty-message` |
| sc6 | Diff en ligne | `artifact-history-diff` |
| sc6 | Passage ajouté | `artifact-history-diff-added` |
| sc6 | Passage retiré | `artifact-history-diff-removed` |
| sc6 | Message d'absence de différence | `artifact-history-no-difference-message` |
| sc7 | Liste du journal des décisions | `decision-log-list` |
| sc7 | Une entrée du journal | `decision-log-entry` |
| sc7 | Mention de la décision remplacée | `decision-log-entry-replaces` |
| sc7 | Message de journal vide | `decision-log-empty-message` |
| sc8 | Graphe global | `global-graph` |
| sc8 | Nœud du graphe global | `global-graph-node` |
| sc9 | Liste des repositories liés | `linked-repositories-list` |
| sc9 | Un repository lié | `linked-repositories-row` |
| sc9 | Message d'absence de repository | `linked-repositories-empty-message` |

## Interactions

- Un clic ou Entrée sur une ligne d'artefact ou sur un nœud ouvre la page visée (`req-016#ac1`, `req-022#ac2`, `req-023#ac3`) ; il n'y a pas de double clic.
- Chaque ouverture d'un écran relit le vault : un lien retiré ou un repository ajouté apparaît à l'ouverture suivante (`req-021#ac2`, `req-027#ac3`).
- Aucune confirmation n'est demandée : aucune action ne modifie un artefact.

**Interdit partout :** une action qui modifie un artefact `[document]` (`product-knowledge/PRD.md`, Hors périmètre), une information portée par la seule couleur, un émoji `[document]` (`inbox/design-system-agentic-factory.md`, sections Color et Iconography), un écran vide sans message (`req-016#ac2`).

## Accessibilité

- **Niveau visé :** non fixé ; les contraintes d'entreprise n'en disent rien (non documenté dans les contraintes d'entreprise) et la norme reste à choisir (`cap-nfr#q4`).
- Tout se manie au clavier et se lit au lecteur d'écran, ce que `cap-nfr` pose comme intention `[document]`.
- Le focus est toujours visible : anneau `focus` en `navy`, décalé de 2 px (`design`, Élévation et profondeur).
- Un statut n'est jamais porté par la seule couleur : la pastille de statut écrit le mot (`design#cp1`).
- Les liens sortants et entrants de sc5 sont la version en texte du graphe local, qui les précède dans l'ordre de lecture `[hypothèse]` (`experience#q23`).
- Les passages ajoutés et retirés du diff en ligne sont annoncés comme tels, car la couleur ne suffit pas (`design#cp6`) `[hypothèse]`.
- La langue de la page est le français.

## Décisions

- **d1** · 2026-10-20 · L'experience est réécrite pour agf-studio le 2026-10-20 : elle décrit une application de lecture d'un vault agf-method (dix écrans dont la discussion, plus tard), à la place des écrans, des états et de l'accessibilité de BMAD-IHM. Décision de la demande de réécriture, [déclaré].
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, inbox/cadrage-agf-studio-2026-10-20.md), réorientation prd#d2, et exception au design system de l'entreprise design#d1. Ce qu'on abandonne : les écrans par rôle, la validation, l'export forensique, les demandes de modification et l'onboarding. Les lignes sc1 à sc17, st1 à st42 et les identifiants de test de l'ancienne direction ne sont pas repris ; la numérotation sc1…, st1… recommence pour les écrans d'agf-studio, qu'aucun ticket ne cite encore.
  - Décidé par : exécution headless

## Questions ouvertes

- **q14** · 2026-10-20 · open · Comment l'utilisateur passe-t-il d'un écran d'un vault à un autre (aperçu, journal des décisions, graphe global, repositories liés) : une navigation du vault présente partout, et que montre sc1 quand un seul vault est configuré ? Aucune source ne décrit la navigation ; l'experience la pose comme une navigation du vault sur tous ses écrans [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q15** · 2026-10-20 · open · Quels requirements décrivent les comportements que l'experience pose sans en avoir : l'aperçu du vault (comptes par type et par statut, sans requirement), l'écran sans vault configuré, la lecture de l'historique d'un fichier qui échoue, et le chargement ou l'échec de lecture d'un écran ? Ce sont des constats pour agf-capability ; l'experience ne les invente pas, ses états st2, st14 et st19 les marquent non décrits.
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
- **q16** · 2026-10-20 · open · Comment la liste des artefacts se regroupe-t-elle (par type, par statut, ou l'un dans l'autre), dans quel ordre, et avec ou sans recherche ? Le cadrage et le brief parlent d'une liste par type et par statut, req-015 la laisse sans tri, filtre ni recherche, et le design system trie ses lignes de feuille de route du bloqué au reste ; le design system n'a pas d'arbre.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q17** · 2026-10-20 · open · Quels statuts comptent pour « ce qui est en cours » et pour « ce qui est prévu » dans l'aperçu du vault ? Le cadrage parle de ce qui existe, de ce qui est en cours et de ce qui est prévu [déclaré] sans lier ces mots aux statuts de la méthode ; les familles de pastilles du design (cp1) sont une hypothèse de rangement, non une définition de ces trois mots.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q18** · 2026-10-20 · open · Par quel geste l'utilisateur choisit-il deux versions dans l'historique d'un artefact, et quelles versions sont comparées par défaut ? req-025 dit « choisit deux versions » sans geste ni valeur par défaut (par exemple la version courante et la précédente).
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q19** · 2026-10-20 · open · Comment la frise de l'historique et du journal des décisions se groupe-t-elle (par jour ou par modification), comment montre-t-elle la décision qui en remplace une autre, quels types d'entrée distingue-t-elle, et avec quelle précision de date ? Les entrées du journal portent une date sans heure, une modification git en porte une [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q20** · 2026-10-20 · open · Quel format de date l'interface affiche-t-elle : JJ/MM/AAAA, que le design system donne pour les tables et les champs, ou AAAA-MM-JJ, celui des artefacts et du glossaire de la méthode ? L'experience écrit JJ/MM/AAAA dans ses exemples [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q21** · 2026-10-20 · open · Un écran d'agf-studio a-t-il une action principale, donc un bouton principal en sun ? Le design system veut un seul bouton principal par vue et agf-studio est une vue en lecture : aucun écran décrit ici n'en porte, et les ouvertures de page passent par des lignes et des liens.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q22** · 2026-10-20 · open · Comment nomme-t-on dans l'interface les notions de git et du vault qu'une règle d'interface écarte : le remote et la branch d'un repository lié (req-027), l'auteur d'une modification, les valeurs de statut en anglais (in-progress) ? Le brouillon du kit antérieur demande aucun mot de git ni de markdown dans l'interface [document], req-027 demande le remote et la branche, et le glossaire de la méthode garde ces mots en anglais.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q23** · 2026-10-20 · open · Quelle alternative en texte pour les graphes local et global (liste des voisins, résumé lu par le lecteur d'écran, parcours au clavier de nœud en nœud) ? L'experience pose les listes de liens de sc5 comme version en texte du graphe local [hypothèse] ; le graphe global, de plus de cent nœuds, n'a pas de version en texte, hors la liste des artefacts de sc3.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q24** · 2026-10-20 · open · Où et comment s'ouvre la discussion avec le super agent (panneau à côté de l'artefact, ouverture et fermeture, conversation gardée d'un artefact à l'autre) ? req-029 la pose à côté de l'artefact sans plus ; elle est pour plus tard et aucune journey ne l'atteint, si bien que sc10 n'a ni état ni identifiant de test.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q25** · 2026-10-20 · open · Quels navigateurs et quelle largeur minimale d'écran agf-studio prend-il en charge, et que voit-on en dessous ? Aucune source d'agf-studio ne le dit : « poste de travail » vient du brief de cette réécriture et de l'ancienne direction [hypothèse], et les contraintes d'entreprise ne le couvrent pas (non documenté).
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
