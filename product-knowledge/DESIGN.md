---
type: design
title: Design d'agf-studio
status: draft
template_version: 2
---

# Design d'agf-studio

## Marque et style

- **Socle :** design system « Agentic Factory » `[document]` (copie de référence du 2026-10-20, `inbox/design-system-agentic-factory.md`), employé à titre d'exception à la place du design system de l'entreprise `ck:6-developpement-frontend-angular` · `7599d1c` (`design#d1`).
  Les tokens y portent le nom du design system, sans préfixe `--`.

agf-studio est un outil de lecture : il montre des artefacts, leurs liens et leur histoire, et n'écrit rien.
Il hérite de quatre principes du design system `[document]` (même copie, section Principles) : chaque couleur a un seul rôle, les chiffres passent en premier, une seule chose est mise en valeur par vue, et la structure vient de filets et de panneaux, jamais d'ombres.
Il doit donner une impression de calme : un fond blanc, des panneaux chauds, un texte taupe, et de la couleur seulement là où elle dit quelque chose.
Il n'est ni un tableau de bord de santé de projet, ni un éditeur : aucune pastille ne juge un artefact, et aucun élément n'invite à modifier.
Le design est celui du design system, sans son vocabulaire de feuille de route : les statuts de la méthode sont des états de cycle de vie, pas une santé (voir « Composants », cp1).
Le design ne reprend plus les tokens du code hérité : le code n'est plus sa source.

## Couleurs

Tous les tokens sont hérités du design system `[document]` (même copie, section Tokens, Color) ; la valeur est donnée pour la lecture.
Un statut n'est jamais jaune : `sun` et `sun-tint` ne portent aucun statut.

| Token | Valeur | Usage | Jamais pour |
|---|---|---|---|
| `background` | héritée (#ffffff) | Fond de la page et des pastilles « À venir » | Un panneau, qui prend `surface` |
| `surface` | héritée (#f5f3ed) | Panneaux, tuiles, en-têtes de table, blocs de code, pastilles « Prêt », « Terminé » et « Retiré » | Le fond de la page |
| `ink` | héritée (#4b3c3c) | Tout le texte, les traits du graphe, l'icône ✓ | Un statut en bonne santé ou en retard `[hypothèse]` |
| `ink-muted` | héritée (#6e6a5f) | Texte secondaire : légendes, sources, auteurs, dates | Un texte plus clair que lui (règle du design system) ; un texte sur `navy-tint` (4,2:1) |
| `line` | héritée (#e3dfd5) | Filets de séparation, contours de carte, anneau de la pastille « À venir » | Une bordure qui porte un sens : c'est `line-strong` |
| `line-strong` | héritée (#8c857a) | Bordures qui portent un sens : anneau creux « À venir », point « Retiré », contour d'un champ, anneau en pointillé d'un lien introuvable `[hypothèse]` | Un filet décoratif |
| `navy` | héritée (#1d418a) | Liens, anneau de focus, point des pastilles « Prêt » et « Actif » | Un statut de santé `[hypothèse]` |
| `navy-tint` | héritée (#dfe4ef) | Fond de la pastille « Actif », fond d'un passage ajouté dans le diff en ligne | Un état d'alerte |
| `red` | héritée (#af282c) | Seul le statut `blocked`, comme dans le design system | Un lien introuvable (traitement neutre, cp2), un passage retiré du diff en ligne (retirer n'est pas un défaut) |
| `red-tint` | héritée (#f4e1e1) | Fond de la pastille « Bloqué » | Tout statut autre que `blocked`, un lien introuvable |
| `sun` | héritée (#ffcd00) | Fond du bouton principal, s'il en existe un (`experience#q21`) | Du texte, un trait fin, un statut, une tuile |
| `sun-tint` | héritée (#fff2bf) | Surlignage de la ligne ou du nœud de l'artefact lu `[hypothèse]` | Un statut |

- `ink` sur `background` : contraste visé 10,4:1, annoncé par le design system.
- `ink` sur `surface` : contraste visé 9,4:1, annoncé par le design system.
- `ink-muted` sur `background` : contraste visé 5,4:1 ; sur `surface` 4,9:1, annoncés par le design system.
- `navy` sur `background` : contraste visé 9,7:1, annoncé par le design system.
- `red` sur `background` : contraste visé 6,6:1, annoncé par le design system ; sur `red-tint`, 5,3:1, calculé à partir des valeurs du design system `[hypothèse]`.
- `ink` sur `navy-tint` : 8,2:1, calculé à partir des valeurs du design system `[hypothèse]` ; `ink-muted` n'est jamais posé sur `navy-tint` (4,2:1, sous 4,5:1).
- `ink` sur `sun` : 7,0:1, annoncé par le design system.
- `ink` sur `sun-tint` : 9,3:1, calculé à partir des valeurs du design system `[hypothèse]` ; `ink-muted` n'est pas posé sur `sun-tint`.

## Typographie

Les styles sont ceux du design system `[document]` (même copie, section Type), employés sans valeur en pixels littérale.
Écran seulement : les styles `slide-*` ne servent pas.

| Token | Police | Taille | Graisse | Interlignage | Usage |
|---|---|---|---|---|---|
| `display` | héritée (`display`, Bricolage Grotesque) | 48 px | 700 | 1,05 | Non employé avant réponse à `design#q17` |
| `h1` | héritée (`display`) | 32 px | 600 | 1,15 | Titre de la page d'un artefact et titre d'un écran `[hypothèse]` |
| `h2` | héritée (`display`) | 22 px | 600 | 1,25 | Sections d'un artefact, titres de panneau |
| `body` | héritée (`sans`, Hanken Grotesk) | 16 px | 400 | 1,5 | Corps de l'artefact, messages |
| `body-strong` | héritée (`sans`) | 16 px | 600 | 1,5 | Emphase, noms des contrôles |
| `small` | héritée (`sans`) | 14 px | 400 | 1,45 | Texte secondaire, cellules de table `[hypothèse]` |
| `label` | héritée (`mono`, JetBrains Mono) | 12 px | 500 | 1,3 | Pastilles, tags, type d'un nœud, en capitales |
| `kpi-value` | héritée (`mono`) | 40 px | 500 | 1 | Compte d'une tuile d'aperçu |
| `code` | héritée (`mono`) | 14 px | 400 | 1,5 | ID, remote, chemin du fichier source, code |

Bricolage Grotesque sert aux titres seulement, Hanken Grotesk à tout ce qui se lit, JetBrains Mono aux ID, aux libellés et aux nombres.
Les trois fichiers de police ne sont pas dans la copie du design system, et la licence de deux d'entre eux n'y est pas dite (`design#q18`).
Le rendu du markdown suit ce tableau (cp9).

## Mise en page et espacements

| Token | Valeur | Usage |
|---|---|---|
| `space-xs` | héritée (4 px) | Écart entre une icône et son libellé, remplissage d'un tag |
| `space-sm` | héritée (8 px) | Écart à l'intérieur d'un composant |
| `space-md` | héritée (16 px) | Remplissage d'un panneau, écart entre éléments liés |
| `space-lg` | héritée (32 px) | Écart entre groupes |
| `space-xl` | héritée (64 px) | Écart entre sections d'un écran |

- Largeur maximale du contenu : `content-max-w`, héritée (1200 px) `[hypothèse]` ; la mesure de lecture du corps d'un artefact n'est pas donnée par le design system (`design#q14`).
- La grille est celle du design system : `grid-cols` (12) et `gutter` (24 px) `[hypothèse]`.
- La largeur du panneau latéral n'est pas fixée (`design#q16`).

## Élévation et profondeur

| Token | Valeur | Usage |
|---|---|---|
| `hairline` | héritée (1 px) | Filets, contours de panneau et de pastille |
| `stroke` | héritée (1,5 px) | Contour d'un nœud du graphe, traits des liens, icônes |
| `focus` | héritée (2 px) | Anneau de focus en `navy`, décalé de 2 px |

Aucune ombre, aucun dégradé, aucun halo : la structure vient de `line` et de `surface`.
Une infobulle ou un menu, que le design system ne définit pas, suit la même règle (`design#q15`).

## Formes

| Token | Valeur | Usage |
|---|---|---|
| `radius-none` | héritée (0 px) | Cellules de table, traits, données |
| `radius-sm` | héritée (4 px) | Boutons, champs, nœuds du graphe, tags de frontmatter `[hypothèse]` |
| `radius-md` | héritée (8 px) | Panneaux, tuiles, blocs de code ; le plus grand rayon du système |
| `radius-full` | héritée (999 px) | Pastilles de statut, points |

Le design system donne `radius-sm` aux badges dans son tableau de rayons et `radius-full` aux pastilles de statut dans son code : le tag prend `radius-sm` pour se distinguer d'une pastille, ce qu'une réponse de l'UX Designer confirme ou change (`design#q8`).

## Composants

Repris du socle sans changement : bouton secondaire (`.af-btn`, hauteur 36 px, bordure `line-strong`, focus `focus` en `navy`) ; tuile d'indicateur (KpiTile) pour le compte d'un groupe de statuts dans l'aperçu, sur `surface`, avec `kpi-value` (une tuile par groupe : en cours, prévu, en vigueur, voir cp15) ; icônes en traits de 1,5 px (famille proche de Lucide, 16, 20 ou 24 px, en `ink` ou `ink-muted`, jamais pleines, jamais d'émoji) `[document]` (même copie, section Iconography).
Non employés : le nœud d'architecture (ArchNode), dont les six genres ne correspondent pas aux types d'artefacts, la ligne de flux (StreamRow) avec sa barre de progression, le style de graphique (ChartStyle), car aucun graphique de données n'est prévu.
La bibliothèque de composants du front est une décision de l'Architect (`design#q19`) ; les composants ci-dessous sont décrits par leurs tokens, non par leur bibliothèque.

| ID | Composant | Anatomie et tokens | États visuels |
|---|---|---|---|
| cp1 | Pastille de statut | Pastille du design system (StatusBadge) : `label` en capitales, `radius-full`, point ou marque, remplissage `space-xs` ; le texte est la valeur du statut telle que la méthode l'écrit (`in-progress`) `[hypothèse]` (`design#q9`). Les 14 statuts de la méthode se rangent dans six familles, ci-dessous | Un seul état : normale, en lecture seule, sans survol ni focus |
| cp2 | Tag de frontmatter | `label` en capitales, `radius-sm`, fond `surface`, contour `line`, remplissage `space-xs` ; le type s'écrit en `label`, un ID en `code` ; les champs de lien ne sont pas rendus en tags : ils sont dans la liste des liens (`req-017#ac2`, cp13) ; si un ID peut ouvrir l'artefact, voir `experience#q26` | Normal ; focus au clavier (anneau `focus`) si le tag ouvre un artefact (`experience#q26`) |
| cp3 | Ligne d'artefact | Ligne séparée par un filet `line`, remplissage vertical `space-sm` et horizontal `space-md` : type en `label` (`ink-muted`), titre en `body-strong` (`ink`), ID en `code` (`ink`), pastille cp1 à droite ; sous le titre, le chemin du fichier source en `code` et `ink-muted` (`req-019#ac1`) ; écart de `space-sm` entre les éléments ; sans barre de progression | Normale ; survol et focus : fond `surface` ; ligne de l'artefact lu : fond `sun-tint` `[hypothèse]` |
| cp4 | Panneau latéral | Fond `surface`, `radius-md`, filet `hairline` `line`, remplissage `space-md`, titre en `h2` ; il porte la liste des liens (cp13) puis le graphe local, séparés par `space-md` ; une phrase d'absence de lien en `body` et `ink-muted` | Ouvert, seul état défini ; replié et fenêtre étroite non définis (`design#q16`) ; liste sans lien : la phrase d'absence à la place de la liste |
| cp5 | Nœud et lien du graphe | Nœud : contour `stroke` en `line-strong`, fond `surface`, `radius-sm`, type en `label` (sans couleur par type, `design#q11`), ID en `code` ; lien : trait `stroke` en `ink`, flèche dans le sens du lien ; aucun trait pointillé `[hypothèse]` (`design#q12`) | Normal ; survol et focus : contour `ink` et anneau `focus` ; nœud de l'artefact lu : fond `sun-tint` ; nœud introuvable : anneau en pointillé `line-strong`, fond `background` et mot « introuvable » `[hypothèse]` |
| cp6 | Diff en ligne | Dans le texte de l'artefact : passage ajouté sur fond `navy-tint`, passage retiré en `ink-muted` barré sur fond `surface` ; aucun `+` ni `-` en début de ligne (`req-025#ac2`) `[hypothèse]` (`design#q13`) | Ajouté ; retiré ; inchangé (texte normal) |
| cp7 | Frise des modifications et des décisions | Filet vertical `line`, un point `radius-full` par entrée (8 px, `line-strong`), entrées séparées par `space-md`, écart de `space-sm` entre le point et le texte ; date en `label` (`ink-muted`), texte en `body` (`ink`), rôle ou auteur en `small` (`ink-muted`), artefact d'origine et type d'entrée (décision, question) en tags cp2 | Normale ; focus d'une entrée (anneau `focus`) ; entrée remplacée : texte en `ink-muted` et mention de la décision qui la remplace |
| cp8 | Message d'état | Panneau `surface`, `radius-md`, remplissage `space-md`, titre en `h2` (`ink`), phrase en `body` (`ink`), sortie en lien `navy`, icône de 20 px en `ink-muted`, écart `space-sm` ; sans illustration (`design#q17`) `[hypothèse]` | Un seul état par message : chargement (icône et phrase « Chargement… » en `ink-muted`, sans animation définie), vide, introuvable, erreur |
| cp9 | Rendu du markdown | Colonne de lecture ; `#` en `h1`, `##` en `h2`, paragraphes et listes en `body` (`ink`), emphase en `body-strong`, code en ligne et ID en `code` sur `surface`, bloc de code en `code` sur `surface` avec `hairline` et `radius-md`, liens en `navy` ; `space-md` entre deux blocs et `space-lg` avant un `h2` ; citations et titres de niveau 3 et 4 non définis (`design#q14`) `[hypothèse]` | Normal ; lien : survol et focus avec l'anneau `focus` |
| cp10 | Ligne de repository lié | Ligne séparée par un filet `line`, remplissage vertical `space-sm` et horizontal `space-md` : nom en `body-strong` (`ink`), remote en `code` (`ink`), branch en `label` (`ink-muted`), écart `space-md` | Normale ; lecture seule, sans action |
| cp11 | Sélecteur de vault | Liste de lignes séparées par un filet `line`, titre de l'écran en `h1` ; chaque élément : nom du vault en `body-strong` (`ink`), remplissage `space-sm` et `space-md` | Élément normal ; survol et focus : fond `surface` et anneau `focus` ; élément d'un vault qui ne s'ouvre pas : phrase en cp8 au-dessus de la liste, l'élément reste dans la liste |
| cp12 | Navigation du vault | Bande de liens en `body-strong` (`navy`) au-dessus du contenu, séparée du contenu par un filet `line`, écart `space-md` entre liens ; nom du vault en `label` (`ink-muted`) ; sa forme (en-tête ou barre latérale) n'est pas fixée (`experience#q14`) `[hypothèse]` | Lien normal ; lien de l'écran courant : `ink` et soulignement ; focus : anneau `focus` |
| cp13 | Ligne de lien | Ligne séparée par un filet `line`, remplissage vertical `space-sm` : ID en `code` (`ink`), titre en `body` (`ink`), pastille cp1 à droite, écart `space-sm` | Normale ; lien introuvable : l'ID en `code` dans un anneau en pointillé `line-strong` suivi du mot « introuvable » en `ink-muted` `[hypothèse]` ; survol et focus selon `experience#q26` |
| cp14 | Choix de deux versions | Dans la frise cp7, un contrôle par entrée pour la désigner comme version à comparer ; son geste n'est pas fixé (`experience#q18`) ; l'entrée choisie porte un contour `ink` de `hairline` | Non choisie ; choisie ; deux choisies : le diff cp6 s'affiche sous la frise `[hypothèse]` |
| cp15 | Aperçu du vault | Trois tuiles d'indicateur sur `surface` (en cours, prévu, en vigueur), libellé du groupe en `label`, compte en `kpi-value`, écart `space-md` ; sous elles, par type, une ligne `body-strong` suivie des comptes par statut en `code` (`ink`) ; un compte de plus de 999 s'écrit avec une espace insécable `[hypothèse]` (`req-030`) | Tuile normale ; l'état du contrôle qui liste un statut n'est pas défini (`experience#q27`) |
| cp16 | Chemin du fichier source | Libellé « Fichier source : » en `small` (`ink-muted`) suivi du chemin en `code` (`ink-muted`) ; sur la page d'un artefact, sous le titre ; dans la liste, sous le titre de la ligne cp3 | Normal ; un chemin long passe à la ligne sans couper un mot `[hypothèse]` |

**Familles de pastilles.** Les statuts de la méthode sont des états de cycle de vie, pas une santé de projet : le design system réserve ses couleurs `status-*` à la santé d'une feuille de route `[document]` (même copie, section Color).
Seul `blocked` a le même sens que `status-blocked` (« a besoin d'une décision ») et prend `red` ; les autres statuts prennent des fonds neutres `[hypothèse]`.
Le même mot veut dire des choses proches d'un type à l'autre (`active` : en vigueur pour un requirement, approuvé pour le PRD) : le rangement se fait par mot, avec une note de type.
Le tableau ci-dessous est une `[hypothèse]` et il s'écarte d'une règle du design system `[document]` (même copie, section StatusBadge) : « Don't invent extra states or colors » et « Use the same six states everywhere ». Les familles « Prêt », « Actif » et « Retiré » sont des états ajoutés ; l'exception est demandée dans `design#q10`.

| Famille `[hypothèse]` | Statuts de la méthode | Fond | Texte | Marque |
|---|---|---|---|---|
| À venir | `draft`, `new`, `proposed`, `parked`, `not-measurable` | `background`, anneau `hairline` `line` | `ink-muted` | anneau creux `line-strong` |
| Prêt | `validated`, `ready` | `surface` | `ink` | point plein `navy` |
| Actif | `exploring`, `in-progress`, `active` | `navy-tint` | `ink` | point plein `navy` |
| Bloqué | `blocked` | `red-tint` | `red` | ✕ en `red` |
| Terminé | `done` | `surface` | `ink` | ✓ en `ink` |
| Retiré | `retired`, `dropped` | `surface` | `ink-muted` | point plein `line-strong` |

- `promoted`, statut d'une opportunity que la méthode calcule sans l'écrire, n'est rangé nulle part : il n'est pas dans les statuts que `resolve.py` donne pour le type (`design#q10`).
- `in-progress` ne prend pas `photon` : le design system l'emploie pour « en bonne voie », ce qu'un statut de cycle de vie ne dit pas `[hypothèse]` (`design#q10`).
- « Prêt », « Actif » et « Terminé » ne se distinguent que par le mot, le fond et la marque, jamais par la couleur seule ; « Prêt » et « Terminé » ont le même fond `surface` et le même texte `ink`, et ne diffèrent que par la marque (point `navy` contre ✓ en `ink`) `[hypothèse]`.
- Le code couleur est le même pour tous les types : une feature `active` et un requirement `active` ont la même pastille (`req-017#ac3`) ; `active` et `retired` en ont deux différentes (`req-017#ac4`).

## À faire, à éviter

| À faire | À éviter |
|---|---|
| Écrire le mot du statut dans chaque pastille, et en doubler la couleur d'une marque `[document]` (même copie, section StatusBadge) | Porter un statut par la seule couleur |
| Réserver `red` à `blocked` ; marquer un lien introuvable par un anneau en pointillé `line-strong` et le mot « introuvable » `[hypothèse]` | Du rouge pour un lien introuvable, un fond rouge pour un passage retiré ou un statut `retired` |
| Ne jamais employer le jaune pour un statut `[document]` (même copie, section Color) | Un statut en `sun` ou en `sun-tint` |
| Séparer par un filet `line` ou un panneau `surface` | Une ombre, un dégradé, un halo `[document]` (Principles) |
| Tracer l'anneau creux de la pastille « À venir » par une bordure | L'ombre interne que le code du design system emploie pour cet anneau |
| Une seule chose mise en valeur par écran : le nœud ou la ligne de l'artefact lu | Plusieurs surlignages en concurrence |
| Des icônes en traits de 1,5 px | Une icône pleine, un émoji, un dessin en trois dimensions |
| Les nombres, ID et libellés en `mono`, les titres en `display`, le reste en `sans` | Mélanger les trois familles dans une même phrase |
| Écrire un format français : virgule décimale, milliers groupés par une espace insécable (`12 480`), espace insécable avant `:`, `;`, `?`, `!` et dans les « guillemets » ; le format des dates reste ouvert (`experience#q20`) | Une espace fine U+202F, absente de Hanken Grotesk et de JetBrains Mono `[document]` (Locale) |

## Questions ouvertes

- **q7** · 2026-10-20 · open · Quelle date de revue pour l'exception au design system de l'entreprise (design#d1) ? La convention de la méthode veut une date « À revoir le » sur une exception ; le cadrage acte l'exception sans date de revue [déclaré], et aucune source n'en donne.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q8** · 2026-10-20 · open · Un tag de frontmatter a-t-il un coin de 4 px (radius-sm) ou en pilule (radius-full) ? Le design system donne radius-sm aux badges dans son tableau de rayons et radius-full aux badges de statut dans son code ; cp2 retient radius-sm [hypothèse] pour distinguer le tag de la pastille de statut.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q9** · 2026-10-20 · open · Que dit le texte d'une pastille de statut : la valeur du statut telle que la méthode l'écrit (in-progress), ou un mot français (En cours) ? Le product owner parle de « actif, encore en cours » [déclaré], le product glossary donne active et in-progress en exemple [document], le glossaire de la méthode garde les statuts en anglais [document] et le design system veut un mot français toujours écrit [document] ; cp1 retient la valeur de la méthode [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q10** · 2026-10-20 · open · Le design system interdit d'inventer des états et des couleurs (« Don't invent extra states or colors », « Use the same six states everywhere ») : accepte-t-on l'exception des six familles de pastilles (À venir, Prêt, Actif, Bloqué, Terminé, Retiré) pour les 14 statuts de la méthode, alors que le design system n'en a que cinq ? Les familles distinguent-elles assez les statuts, faut-il distinguer « Prêt » de « Actif » d'un coup d'œil, in-progress peut-il prendre photon (le design system le range sous « en bonne voie »), et quel rang pour promoted, statut calculé d'une opportunity que resolve.py ne liste pas ? Le rangement vient d'une analyse de la coordination, pas d'une source du design system [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q11** · 2026-10-20 · open · Quelle couleur ou quelle marque distingue les types d'artefacts (feature, requirement, capability, journey…) dans la liste et dans les graphes, et quelles icônes pour les types et pour les entrées de l'historique ? Les six genres du nœud d'architecture du design system ne correspondent pas aux types d'artefacts, l'ordre catégoriel de ChartStyle met orange, réservé à « à risque », en troisième, et le design system donne une famille d'icônes sans en choisir. En attendant, le type s'écrit en mots dans le nœud et dans la ligne [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q12** · 2026-10-20 · open · Que veulent dire un trait plein et un trait pointillé dans les graphes, comment s'affichent le nœud survolé, sélectionné ou focalisé, et comment tient un graphe global de plus de cent nœuds ? Le design system donne au trait plein un appel synchrone et au pointillé un événement asynchrone, ce qui ne s'applique pas à un lien entre artefacts ; cp5 trace tous les liens en trait plein avec une flèche [hypothèse]. Le calcul de la disposition n'est pas dit non plus.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q13** · 2026-10-20 · open · Le diff en ligne emploie-t-il les couleurs jugées du design system (photon pour l'ajout, red pour le retrait) ou des marques neutres ? Le design system juge un delta, bon ou mauvais, et red veut dire « bloqué » : un passage retiré n'est pas mauvais ; cp6 retient navy-tint pour l'ajouté et un texte barré pour le retiré, sans « + » ni « - » en début de ligne car req-025#ac2 l'interdit [hypothèse]. Le grain du diff (mot ou ligne) est à confirmer : req-025#ac1 le montre au mot.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q14** · 2026-10-20 · open · Comment se rendent les éléments du markdown que le design system ne style pas : titres de niveau 3 et 4, citations, police des tables (sans small ou mono, que le design system dit des deux façons), blocs de code clairs, mesure de lecture du corps (content-max-w de 1200 px est trop large pour lire) ? cp9 rend ce que le design system couvre et laisse le reste sans style [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q15** · 2026-10-20 · open · Comment se présentent les champs, les listes de choix, les infobulles, les onglets, la pagination, les fenêtres et les messages brefs, que le design system ne définit pas ? Aucun écran de la première version n'en exige tant que la liste n'a ni recherche ni filtre (req-015, Hors périmètre) ; leur ombre éventuelle, interdite par le design system, est à trancher avec eux.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q16** · 2026-10-20 · open · Quelle largeur pour le panneau latéral de la page d'un artefact (liens et graphe local), peut-il se replier, et que devient-il quand la fenêtre est étroite ? Le design system ne donne que son fond, son filet et son rayon (cp4).
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q17** · 2026-10-20 · open · Où paraissent le logo Bpifrance et le lockup « Agentic Factory » avec le photon dans l'en-tête d'une application web, le style display et les illustrations d'agents ont-ils une place dans agf-studio, et faut-il un mode sombre ? Le design system décrit des présentations et des pages de feuille de route, pas une application ; il n'a pas de mode sombre.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q18** · 2026-10-20 · open · Comment le front obtient-il les polices Bricolage Grotesque et Hanken Grotesk, et quelle est leur licence ? La copie du design system ne contient aucun fichier de police et ne dit pas la licence de ces deux polices ; JetBrains Mono est déjà dans le code hérité sous licence OFL 1.1 [observé], et les trois familles doivent être servies par le produit sans chargement tiers.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
- **q19** · 2026-10-20 · open · Le front garde-t-il Angular Material, thémé avec les tokens du design system, ou construit-il ses composants sur les classes du design system en gardant le CDK ? La copie du design system donne ses tokens en tableaux mais pas son fichier tokens.css : qui l'écrit et le tient à jour ? Le choix revient à l'Architect, qui l'enregistre en décision d'architecture ; l'analyse de la coordination recommande de garder le CDK et de réécrire les composants visibles [hypothèse].
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · agf-studio emploie le design system « Agentic Factory » à la place du design system de l'entreprise (Propulsion), à titre d'exception ; le design est réécrit sur lui le 2026-10-20 et ne reprend plus les tokens du code hérité. Décision du product owner, [déclaré].
  - Raison : Décision 8 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, inbox/cadrage-agf-studio-2026-10-20.md) : le design system de l'entreprise est déclaré obligatoire pour toute UI par ck:6-developpement-frontend-angular@7599d1c [document], et le product owner l'écarte pour ce produit ; la copie du design system est dans inbox/design-system-agentic-factory.md [document]. Cette décision répond à design#q1. Ce qu'on abandonne : la conformité au design system imposé de l'entreprise et la continuité avec les tokens du code hérité. Les lignes cp1 à cp28 de l'ancienne direction ne sont pas reprises ; la numérotation cp1… recommence pour les composants d'agf-studio, qu'aucun ticket ne cite encore. La date de revue de l'exception n'est pas donnée : elle est une question ouverte.
  - Alternatives écartées : Propulsion 8.1.0, le design system de l'entreprise : écarté par le product owner. Les tokens du code hérité (Material 3) : écartés, le code n'est plus la source du design.
  - Décidé par : exécution headless
