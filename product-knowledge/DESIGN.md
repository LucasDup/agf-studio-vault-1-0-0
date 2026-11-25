---
type: design
title: Design d'agf-studio
status: draft
template_version: 3
---

# Design d'agf-studio

## Marque et style

- **Socle :** design system « Agentic Factory » `[document]` (copie de référence du 2026-10-20, `src-005`), employé à titre d'exception à la place du design system de l'entreprise `ck:6-developpement-frontend-angular` · `7599d1c` (`design#d1`), à revoir le 2027-01-31 (`design#d3`).
  Les tokens y portent le nom du design system, sans préfixe `--`.

agf-studio est la plateforme où l'on travaille la méthode avec ses agents : il montre des artefacts, leurs liens et leur histoire, et les agents les écrivent dans une conversation, après une relecture et « OK » (`prd#d12`, `experience#d3`).
Il hérite de quatre principes du design system `[document]` (même copie, section Principles) : chaque couleur a un seul rôle, les chiffres passent en premier, une seule chose est mise en valeur par vue, et la structure vient de filets et de panneaux, jamais d'ombres.
Il doit donner une impression de calme : un fond blanc, des panneaux chauds, un texte taupe, et de la couleur seulement là où elle dit quelque chose.
Il n'est ni un tableau de bord de santé de projet, ni un éditeur : aucune pastille ne juge un artefact, et aucun élément n'invite à éditer un artefact à la main. Les changements de l'agent sont sauvegardés dans la conversation ; « OK » est l'action d'intégration au produit (`experience#d22`).
Le design est celui du design system, sans son vocabulaire de feuille de route : les statuts de la méthode sont des états de cycle de vie, pas une santé (voir « Composants », cp1).
Le design ne reprend plus les tokens du code hérité : le code n'est plus sa source.

**Intention du product owner** `[déclaré]` (product owner d'agf-studio, 2026-10-21, `src-003`, traduction de travail ; `design#d7`) :
« Je veux la meilleure expérience utilisateur possible : tout doit être fluide, clair et soigné.
Le produit doit paraître moderne, vraiment moderne, parce qu'il offre une toute nouvelle façon de travailler.
Mais je ne veux pas tomber dans l'apparence basique, vue partout. »
Il nomme quatre qualités et un refus, ni les moyens ni ce qu'il juge « vu partout » : ce qui suit est une proposition `[hypothèse]` que le product owner corrige en nommant ce qu'il refuse (`design#d9`) ; le 2026-10-23 il a jugé l'interface construite « horrible » (`src-009`).

**Ce que le design system donne déjà dans ce sens** `[document]` (même copie, sections Principles et Illustration) : des filets et des panneaux plutôt que des ombres, une seule chose en valeur par vue (`sun` ou le photon), un photon qui ne s'anime jamais, trois familles typographiques aux rôles séparés (Bricolage Grotesque pour les titres, Hanken Grotesk pour la lecture, JetBrains Mono pour les ID et les libellés), et une illustration d'agent dessinée, au plus une par vue, dont l'œil est le photon.

**Principes de design** `[hypothèse]` (`design#d7`, `design#d9`), chacun vérifiable sur un écran :
- **Le texte de l'artefact est l'interface :** la lecture est centrée et aérée ; Liens, Historique et Journal sont des vues du même artefact, sans quatrième colonne. Les métadonnées détaillées sont dans Propriétés.
- **Un seul élément fort par écran, le reste calme :** un seul fond `sun` ou `sun-tint` par vue (« OK », l'artefact lu, l'étape courante) ; tout le reste est en taupe et en gris ; un second élément fort est un défaut.
- **Le mouvement explique, il ne décore :** un changement arrive de l'endroit d'où il vient (la proposition de l'agent dans le texte lu, un panneau depuis son bord) ; aucune animation sans cause, aucune du photon (durées et réduction du mouvement : `design#q23`).
- **L'agent est présent sans bruit :** le portrait du super agent identifie ses réponses, le texte arrive dans le fil ; les messages de l’utilisateur ont un fond neutre. Une activité concise remplace les détails techniques dans le déroulement normal.
- **Les mots du vault :** types, statuts, ID et chemins de la méthode, écrits tels quels en `label` et `code` (cp1, cp3) ; jamais le vocabulaire d'une console d'administration (tableau de bord, utilisateurs, paramètres).
- **Le geste neuf se voit :** demander, relire dans le texte, puis « OK » est ce qui rend le produit moderne ; ce geste a le plus de place et le seul bouton `sun` (cp17, cp26), et aucun décor ne le concurrence.

Six principes s'y ajoutent `[hypothèse]` (`design#d8`, d'après l'audit de l'interface construite, `src-009`) :
- **Le système se charge avant tout écran :** un fichier de tokens et les trois polices servis par le front (`design#d10`, `design#d11`) ; aucune couleur, taille, espacement ni rayon écrit en dur dans un composant.
- **Les chiffres en `mono` :** dans ftr-013, identité et question à poursuivre précèdent les volumes ; les comptes restent alignés avec leurs pastilles (cp15), sans devenir un taux de réalisation. La tranche navigation conserve ses comptes existants.
- **Filets et panneaux, avec un rythme :** `space-lg` entre groupes, `space-xl` entre sections d'un écran, et le contenu dans `content-max-w` centré ; un écran qui court d'un bord à l'autre ou dont les sections se touchent est un défaut.
- **Un composant par chose :** une seule pastille (cp1), une seule ligne d'artefact (cp3), un seul message d'état (cp8) pour tous les écrans ; une même chose écrite deux fois avec deux styles est un défaut.
- **Lecture rendue, relecture Git :** le corps d'un artefact se lit comme de la prose (cp9) ; sc-014 montre le diff Git des fichiers sources (cp35). Le diff historique cp6 reste soumis à req-025 tant que son alignement n'est pas décidé (`design#d15`).
- **Chaque état est dessiné en place :** chargement (cp29), vide, introuvable, erreur et route inconnue disent une phrase et donnent une sortie (cp8) ; une page blanche n'est jamais un état.

Les signatures qui rendent le produit reconnaissable (`design#q24`) et la liberté prise sur les composants du design system (`design#q25`) restent à trancher ; le mode sombre reste dans `design#q17`.

## Couleurs

Tous les tokens sont hérités du design system `[document]` (même copie, section Tokens, Color) ; la valeur est donnée pour la lecture.
Un statut n'est jamais jaune : `sun` et `sun-tint` ne portent aucun statut.
La table liste les tokens employés ; les écarts de composition et les couleurs de diff ci-dessous sont observés dans le front `4140e0b` après l’alignement demandé sur la maquette (`src-010`, `src-013`). Le socle d’entreprise reste celui de l’exception design#d1, revérifié au pin `ck:6-developpement-frontend-angular@7599d1c` ; cet alignement ne crée pas une nouvelle conformité au socle.

| Token | Valeur | Usage | Jamais pour |
|---|---|---|---|
| `background` | héritée (#ffffff) | Fond de la page et des pastilles « À venir » | Un panneau, qui prend `surface` |
| `surface` | héritée (#f5f3ed) | Panneaux, tuiles, en-têtes de table, blocs de code, pastilles « Prêt », « Terminé » et « Retiré » | Le fond de la page |
| `ink` | héritée (#4b3c3c) | Tout le texte, les traits du graphe, l'icône ✓ | Un statut en bonne santé ou en retard `[hypothèse]` |
| `ink-muted` | héritée (#6e6a5f) | Texte secondaire : légendes, sources, auteurs, dates | Un texte plus clair que lui (règle du design system) ; un texte sur `navy-tint` (4,2:1) |
| `line` | héritée (#e3dfd5) | Filets de séparation, contours de carte, anneau de la pastille « À venir » | Une bordure qui porte un sens : c'est `line-strong` |
| `line-strong` | héritée (#8c857a) | Bordures qui portent un sens : anneau creux « À venir », point « Retiré », contour d'un champ, anneau en pointillé d'un lien introuvable `[hypothèse]` | Un filet décoratif |
| `navy` | héritée (#1d418a) | Liens, anneau de focus, point des pastilles « Prêt » et « Actif » | Un statut de santé `[hypothèse]` |
| `navy-tint` | héritée (#dfe4ef) | Fond de la pastille « Actif » et sélection neutre | Un état d’alerte ou un ajout dans le diff courant |
| `red` | héritée (#af282c) | Statut `blocked` ; repères de retrait du diff quand leur signe est aussi explicite | Un lien introuvable ou un jugement de qualité sur une suppression |
| `red-tint` | héritée (#f4e1e1) | Fond de la pastille « Bloqué » et fond de retrait via `diff-del-bg` | Un statut `retired` ou un lien introuvable |
| `sun` | héritée (#ffcd00) | Fond du bouton principal, un seul par vue : « OK » de la relecture (sc-014), « Se connecter avec GitHub » (sc-011) (`experience#d3`) | Du texte, un trait fin, un statut, une tuile |
| `photon` (`status-on-track`) | héritée (#69cd59) | Seule la barre de la progression de l'espace tant qu'elle n'est pas complète (cp24), comme la barre de progression du design system ; l'œil de l'illustration d'agent | Du texte (2,0:1) ; une pastille de statut d'artefact (cp1) ; une animation ou un changement de couleur du photon `[document]` (même copie, section Color) |
| `sun-tint` | héritée (#fff2bf) | Surlignage de la ligne ou du nœud de l'artefact lu `[hypothèse]` | Un statut |
| `diff-add-bg` | `photon-tint` (#eaf8e8), maquette | Fond d’ajout, accompagné de + ou d’une annonce textuelle | Un statut de qualité |
| `diff-del-bg` | `red-tint` (#f4e1e1), maquette | Fond de retrait, accompagné de − ou du retrait barré | Un échec du produit |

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
| `display` | héritée (`display`, Bricolage Grotesque) | 48 px | 700 | 1,05 | Titre d’accueil, selon la largeur disponible |
| `h1` | héritée (`display`) | 32 px | 600 | 1,15 | Titre de la page d'un artefact et titre d'un écran `[hypothèse]` |
| `h2` | héritée (`display`) | 22 px | 600 | 1,25 | Sections d'un artefact, titres de panneau |
| `body` | héritée (`sans`, Hanken Grotesk) | 16 px | 400 | 1,5 | Corps de l'artefact, messages |
| `body-strong` | héritée (`sans`) | 16 px | 600 | 1,5 | Emphase, noms des contrôles |
| `small` | héritée (`sans`) | 14 px | 400 | 1,45 | Texte secondaire, cellules de table `[hypothèse]` |
| `label` | héritée (`mono`, JetBrains Mono) | 12 px | 500 | 1,3 | Pastilles, tags, type d'un nœud, en capitales |
| `kpi-value` | héritée (`mono`) | 40 px | 500 | 1 | Compte d'une tuile d'aperçu |
| `code` | héritée (`mono`) | 14 px | 400 | 1,5 | ID, remote, chemin du fichier source, code |

Bricolage Grotesque sert aux titres seulement, Hanken Grotesk à tout ce qui se lit, JetBrains Mono aux ID, aux libellés et aux nombres.
Les trois familles sont servies par le front en fichiers variables woff2, sans chargement tiers, sous licence SIL Open Font License 1.1 `[hypothèse]` (`design#d11`) ; les fichiers ne sont pas dans la copie du design system.
Le rendu du markdown suit ce tableau (cp9).

## Mise en page et espacements

| Token | Valeur | Usage |
|---|---|---|
| `space-xs` | héritée (4 px) | Écart entre une icône et son libellé, remplissage d'un tag |
| `space-sm` | héritée (8 px) | Écart à l'intérieur d'un composant |
| `space-md` | héritée (16 px) | Remplissage d'un panneau, écart entre éléments liés |
| `space-lg` | héritée (32 px) | Écart entre groupes |
| `space-xl` | héritée (64 px) | Écart entre sections d'un écran |

- Largeur du lecteur enregistré et du lecteur de conversation : colonne centrée de 104ch au plus ; elle s’élargit par rapport à la maquette de référence sans courir sur toute une grande fenêtre. La conversation conserve une colonne de 760 px au plus pour le fil, la barre des changements et le compositeur.
- La grille est celle du design system : `grid-cols` (12) et `gutter` (24 px) `[hypothèse]`.
- Le lecteur a un espace haut de 32 px, un bas de 64 px et des gouttières de 16 à 48 px selon sa largeur. Les paragraphes deviennent justifiés lorsque leur conteneur atteint 640 px ; les messages de conversation restent alignés à gauche. Tables et code débordants défilent localement au clavier, sans élargir le document.
- La cible est le navigateur sur poste de travail uniquement (`prd#d52`, `design#d24`). Aucune adaptation spécifique au téléphone n'est requise. Les espacements existants et le redimensionnement normal d'une fenêtre de bureau restent applicables sans créer une largeur minimale ni un engagement de support mobile ; l'accès aux commandes et le focus restent utilisables.
- La coque présente une navigation chaude d’environ 272 px à gauche, le lecteur à onglets et la conversation à droite. Le séparateur ajuste leur largeur ; sans lecteur actif, la conversation utilise la zone centrale disponible. Les commandes de masquage/restauration conservent contexte et brouillon.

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

Le design system donne `radius-sm` aux badges dans son tableau de rayons et `radius-full` aux pastilles de statut dans son code : le tag prend `radius-sm` pour se distinguer d'une pastille, et la construction de `ftr-003` l'a livré ainsi `[observé]` (`design#d4`).

## Composants

L’accueil présente d’abord la demande libre, puis les liens compacts vers les questions à poursuivre et l’activité réelle ; les volumes par statut restent disponibles ensuite. Les graphiques ne sont ni une consommation estimée ni un score de progression. La composition et ses limites de données sont détaillées dans sc-002.

Repris du socle sans changement : bouton secondaire (`.af-btn`, hauteur 36 px, bordure `line-strong`, focus `focus` en `navy`) ; bouton principal (`.af-btn--primary`, fond et bordure `sun`, texte `ink`, un seul par vue, libellé qui commence par un verbe ; survol, appui et désactivé non définis) `[document]` (même copie, section Buttons) ; barre de progression de la ligne de flux (`.af-progress`, 8 px de haut, fond `line`, `radius-full`, barre de la couleur du statut, « jalons faits sur total ») pour la seule progression de l'espace (cp24) ; illustration d'agent (capsule, œil `photon`, humeurs rest, hello, thinking, happy, oops…), au plus une par vue, en haut à droite, hors de la zone de données `[document]` (même copie, section Illustration) ; tuile d'indicateur (KpiTile) pour le compte d'un groupe de statuts dans l'aperçu, sur `surface`, avec `kpi-value` (une tuile par groupe : en cours, prévu, en vigueur, voir cp15) ; icônes en traits de 1,5 px (famille proche de Lucide, 16, 20 ou 24 px, en `ink` ou `ink-muted`, jamais pleines, jamais d'émoji) `[document]` (même copie, section Iconography).
Non employés : le nœud d’architecture (ArchNode) et la ligne de flux hors progression. Les graphiques d’activité emploient désormais les valeurs réellement lues, avec leur période et leur disponibilité (cp36).
Le design system ne définit ni champ de saisie, ni case à cocher, ni message de conversation, ni liste de choix (`design#q15`), ni indicateur de chargement (cp29, `design#d12`) : les composants cp21 à cp30 sont composés de ses tokens, et leur composition est une `[hypothèse]` tant que l'UX Designer ne l'a pas confirmée.
Le front n'emploie pas de bibliothèque de composants : il écrit les composants ci-dessous avec les classes et les tokens du design system, le CDK ne servant qu'au comportement `[hypothèse]` (`design#d10`, `adr-001`) ; ils sont décrits par leurs tokens.

| ID | Composant | Anatomie et tokens | États visuels |
|---|---|---|---|
| cp1 | Pastille de statut | Pastille du design system (StatusBadge) : `label` en capitales, `radius-full`, point ou marque, remplissage `space-xs` ; le texte est la valeur du statut telle que la méthode l'écrit (`in-progress`), mise en capitales par le style `[observé]` (`design#d5`). Les 14 statuts de la méthode se rangent dans six familles, ci-dessous | Un seul état : normale, en lecture seule, sans survol ni focus |
| cp2 | Tag de frontmatter | `label` en capitales, `radius-sm`, fond `surface`, contour `line`, remplissage `space-xs` ; le type s'écrit en `label`, un ID en `code` ; les champs de lien ne sont pas rendus en tags : ils sont dans la liste des liens (`req-017#ac2`, cp13) ; le tag n'ouvre pas l'artefact (`experience#d10`) | Normal, sans survol ni focus |
| cp3 | Ligne d'artefact | Ligne séparée par un filet `line`, remplissage vertical `space-sm` et horizontal `space-md` : type en `label` (`ink-muted`), titre en `body-strong` (`ink`), ID en `code` (`ink`), pastille cp1 à droite ; sous le titre, le chemin du fichier source en `code` et `ink-muted` (`req-019#ac1`) ; écart de `space-sm` entre les éléments ; sans barre de progression | Normale ; survol et focus : fond `surface` ; ligne de l'artefact lu : fond `sun-tint` `[hypothèse]` |
| cp4 | Liens de l’artefact | Vue Liens dans le lecteur, sous le même titre et la même barre de vues ; graphe principal puis listes sortantes et entrantes. Aucun bloc dans la navigation ni quatrième colonne. | Actif ; attente ; absence ; indisponible ; vue inactive sans lecture en arrière-plan |
| cp5 | Nœud et lien du graphe | Centre en capsule, voisins en points libellés et flèches selon le sens réel. Filets et palette du socle ; zoom, déplacement et recentrage locaux, connexions mises en évidence au survol/focus. Les relations vers soi-même sont omises ; les noms complets et la liste textuelle restent accessibles. | Centre ; voisin ; survol/focus ; introuvable nommé ; solitaire ; indisponible |
| cp6 | Diff en ligne | Historique : ajout sur `diff-add-bg`, retrait sur `diff-del-bg` en `ink`, retrait barré ; annonces « passage ajouté » et « passage retiré ». Sans signes Git au début des lignes : ce sont des différences de mots dans la prose. | Ajouté ; retiré ; inchangé ; sélection de passage |
| cp7 | Frises Historique et Journal | Filet vertical `line`, marqueurs creux de 9 px ; date et référence en `mono` de 12 px, texte de 16 px, métadonnées en `ink-muted`. Journal directement visible ; Historique utilise le même alignement. | Normale ; version choisie : point plein `navy` ; entrée historique : état et raison écrits, références conservées |
| cp8 | Message d'état | Panneau `surface`, `radius-md`, remplissage `space-md`, titre en `h2` (`ink`), phrase en `body` (`ink`), sortie en lien `navy`, icône de 20 px en `ink-muted`, écart `space-sm` ; sans illustration (`design#q17`) `[hypothèse]` | Un seul état par message : chargement (icône et phrase « Chargement… » en `ink-muted`, sans animation définie), vide, introuvable, erreur |
| cp9 | Rendu du markdown | Colonne centrée de 104ch, texte 16 px/1,6 ; titre de document 32 px, sections 22 px, sous-sections 18 px ; paragraphes espacés de 10 à 12 px selon le lecteur, listes indentées de 22 px. Code de 14 px sur `surface`, coloration syntaxique différée des langages reconnus, sinon texte sûr sans coloration. Liens connus natifs en `navy`, HTML brut échappé et rendu assaini. La prose large seule est justifiée ; code et tables restent défilables au clavier. | Normal ; focus visible ; coloration disponible ou repli texte ; ancre connue ou section absente |
| cp10 | Ligne de repository lié | Ligne séparée par un filet `line`, remplissage vertical `space-sm` et horizontal `space-md` : nom en `body-strong` (`ink`), remote en `code` (`ink`), branch en `label` (`ink-muted`), écart `space-md` | Normale ; lecture seule, sans action |
| cp11 | Sélecteur d'espace (tranche partagée : la tranche locale n'a qu'un espace déclaré) | Liste de lignes séparées par un filet `line`, titre de l'écran en `h1` ; chaque élément : trigramme en `code` (`ink`) puis nom de l'espace en `body-strong` (`ink`), remplissage `space-sm` et `space-md` ; s'appelait « Sélecteur de vault » | Élément normal ; survol et focus : fond `surface` et anneau `focus` ; élément d'un vault qui ne s'ouvre pas : phrase en cp8 au-dessus de la liste, l'élément reste dans la liste |
| cp12 | Navigation de l’espace | Rail chaud d’environ 272 px : identité et actions en haut, conversations et arbre, compte en pied. Le cadre emploie `surface`, `line`, `ink` et des liens discrets au focus visible. | Ouvert ; compact ; lecteur ou conversation masqués ; session indisponible distincte du vide |
| cp13 | Ligne de lien | Ligne séparée par un filet `line`, remplissage vertical `space-sm` : ID en `code` (`ink`), titre en `body` (`ink`), pastille cp1 à droite, écart `space-sm` | Normale ; lien introuvable : l'ID en `code` dans un anneau en pointillé `line-strong` suivi du mot « introuvable » en `ink-muted` `[hypothèse]` ; la ligne ne s'ouvre pas, donc ni survol ni focus (`experience#d10`) |
| cp14 | Choix de deux versions | Cases natives dans la frise cp7 ; la sélection remplit le marqueur en `navy`, sans encadrer toute l’entrée. Deux versions choisies ouvrent le diff cp6 ; une version unique garde son état explicite. | Non choisie ; une choisie ; deux choisies ; lecture indisponible |
| cp15 | Aperçu du vault | Trois tuiles d'indicateur sur `surface` (en cours, prévu, en vigueur), libellé du groupe en `label`, compte en `kpi-value`, écart `space-md` ; sous elles, par type, une ligne `body-strong` suivie des comptes par statut en `code` (`ink`), alignés d'une ligne à l'autre ; chaque statut est une pastille cp1 suivie de son compte, rangée par famille, et c'est elle qui sert de bouton de choix : il n'y a pas de seconde rangée de boutons ; un compte de plus de 999 s'écrit avec une espace insécable `[hypothèse]` (`req-030`) | Tuile normale ; pastille-bouton normale ou pressée (contour `hairline` `ink`, comme l'entrée choisie de cp14, jamais un fond plein sombre), un clic sur la pastille pressée lève le choix (`experience#d11`) `[hypothèse]` (`design#d9`) |
| cp16 | Chemin du fichier source | Dans Propriétés du lecteur, sous « Source du document », chemin en `code` et `ink-muted` ; dans la liste, chemin sous le titre. Provenance de conversation dans une divulgation distincte lorsqu’elle est disponible. | Normal ; chemin long replié sans débordement |
| cp17 | Bouton principal | `.af-btn--primary` du design system : fond et bordure `sun`, texte `ink` en 600 14 px, hauteur 36 px, `radius-sm`, libellé qui commence par un verbe ; un seul par vue : « OK » sur sc-014, « Se connecter avec GitHub » sur sc-011 `[document]` (même copie, section Buttons) | Normal ; focus : anneau `focus` en `navy` ; survol, appui et désactivé non définis par le design system (`design#q15`) |
| cp18 | Panneau de conversation | En-tête compact de 48 px, titre 14 px semi-gras ; fil, retour d’activité et compositeur dans une colonne centrée de 760 px au plus. Compositeur persistant en bas, contexte compact et envoi circulaire de 32 px en `ink`. | Visible ; élargi ; masqué avec accès cp34 ; envoi interdit tant que l’état ne l’autorise pas |
| cp19 | Message de conversation | Auteur visible ; prose 16 px, alignée à gauche. Message utilisateur sur `surface`, largeur de 85 % au plus ; réponse sans bulle avec portrait du super agent de 28 px. Les liens et le code utilisent le même rendu sûr que cp9. | Texte reçu ; texte en cours ; issue explicite ; pas de voix ni de trace d’outil fictive |
| cp20 | Agent qui travaille | Une ligne d’activité calme pendant le travail ; préparation initiale expliquée avec conservation du message en attente. Portrait réel du super agent ; aucune humeur dynamique ou intervention d’un autre agent n’est déduite des seuls événements texte. | Préparation ; travail ; échec expliqué ; état inconnu à vérifier ; reprise si autorisée |
| cp21 | Champ de saisie | Libellé en `body-strong` au-dessus, champ de 36 px de haut avec bordure `hairline` `line-strong`, `radius-sm`, fond `background`, texte en `body` ; aide en `small` (`ink-muted`) dessous ; un jeton est saisi masqué et jamais réaffiché ; sa date d'expiration s'écrit en `small` sous le champ `[hypothèse]` (le design system n'en donne que les tokens « inputs » de `line-strong` et `radius-sm`) | Normal ; focus : anneau `focus` ; refusé : message d'état cp8 au-dessus du champ, sans bordure rouge (`red` est réservé à `blocked`) |
| cp22 | Case à cocher | Non définie par le design system (`design#q21`) ; en attendant, carré de 16 px, bordure `hairline` `line-strong`, `radius-sm`, ✓ en `ink` une fois cochée `[hypothèse]` | Non cochée ; cochée ; focus : anneau `focus` |
| cp23 | Étape du setup | Ligne comme cp3 : marque à gauche (anneau creux `line-strong` à faire, ✓ en `ink` faite, glyphes du design system), titre de l'étape en `body-strong`, explication en `small` (`ink-muted`) ; l'étape courante est la seule mise en valeur de la vue, sur fond `sun-tint` `[hypothèse]` | À faire ; courante ; faite ; passée |
| cp24 | Progression de l'espace | Liste des types de la connaissance produit, chacun avec la marque de cp23, puis la barre de progression du design system (`.af-progress`, 8 px, fond `line`, `radius-full`) dont la longueur est « types faits sur total » et dont le compte s'écrit en `code` (« 5 types sur 10 ») ; barre en `photon` tant qu'elle n'est pas complète, en `ink` (`status-done`) une fois complète, avec ✓ et « Documentation complète » en `body-strong` `[document]` (même copie, sections StreamRow et Color) | En cours ; complète |
| cp25 | Ligne de conversation | Ligne comme cp3 : sujet en `body-strong`, artefact de départ en `code`, participants en `small` (`ink-muted`), état écrit en mots en `label` (`ink-muted`), sans pastille de couleur, car les états d'une conversation ne sont pas des statuts du design system `[hypothèse]` | Normale ; survol et focus : fond `surface` ; abandonnée : date de fin de rétention en `small` |
| cp26 | Relecture des changements | Diff Git natif de l’index cp35 avant la commande principale « Valider et enregistrer le commit » ; consultation des commits approuvés et du cumul distincte. La commande « Terminer et publier » annonce sa portée globale et son résultat distant ; erreur/point produit via cp8. | Index relu ; périmé ; commit approuvé ; synchronisation ; conflit ; push rejeté/inconnu ; publié |
| cp27 | Choix des repositories | Liste de lignes comme cp10, chacune précédée d'une case cp22, avec le rôle du repository en `small` (`ink-muted`) sous son nom | Non choisi ; choisi |
| cp28 | Inviter un membre | Bouton `.af-btn` « Inviter un membre » dans l'en-tête de cp18 ; la liste des membres de l'espace qu'il ouvre n'est pas définie par le design system (`design#q15`) | Non défini |
| cp29 | Squelette de chargement | Remplace le contenu attendu par des blocs `surface` de `radius-md`, aux dimensions de ce qui arrive : une tuile cp15 par tuile, une ligne cp3 par ligne, des lignes de `body` pour un texte ; sans ombre, sans dégradé ; le texte « Chargement… » reste présent pour le lecteur d'écran, dans un message annoncé poliment `[hypothèse]` (`design#d12`) | Un seul état, fixe ; aucun mouvement défini (`design#q23`) |
| cp30 | Groupe d'artefacts repliable | En-tête d'un groupe de la liste cp3, un par type : bouton qui occupe la ligne, icône chevron de 16 px en `ink-muted` (trait de 1,5 px), nom du type en `body-strong` (`ink`), nombre d'artefacts en `code` (`ink-muted`), filet `line` dessous, remplissage `space-sm` et `space-md` ; les lignes cp3 du type sont dessous, séparées par `space-lg` du groupe suivant `[hypothèse]` (`design#d12`) | Replié (le chevron vers la droite) à l'ouverture de l'écran ; ouvert (vers le bas) ; survol et focus : fond `surface` et anneau `focus` ; quand un statut est choisi, les groupes qui ont des artefacts de ce statut s'ouvrent et les autres disparaissent |
| cp31 | Arbre de navigation | Sections Connaissance et Livraison séparées ; tous les artefacts suivent leurs dossiers sourcePath réels, y compris les documents vivants. Titres et casse source conservés, clé secondaire masquée seulement si redondante. Agents, Méthode et Repositories liés gardent leurs accès propres. | Branche ouverte/repliée ; sélection ; focus ; attente ; erreur ; aucun faux dossier de type |
| cp32 | Onglets d'artefacts | Barre compacte au-dessus de cp9 ; titre en `body`, clé en `code` seulement si distincte du libellé sans tenir compte de la casse, fermeture attachée à chaque onglet avec nom accessible ; liste et masquage attachés à cette même barre, aucun contrôle flottant détaché. Sélection soulignée par `navy`, bordure `line`, focus `focus`. Menu « Tous les onglets » reprend cp8 pour son état vide ; aucune couleur de statut ne sert à la sélection. | Sélectionné ; non sélectionné ; focus ; débordement en menu |
| cp33 | Recherche d’artefacts | Dialogue de recherche depuis le rail ; saisie titre/ID, résultats avec titre, type et statut. Fermer ou Échap restitue le focus au déclencheur ; aucun changement de contexte de conversation. | Vide ; résultats ; aucun résultat ; attente ; erreur réessayable |
| cp34 | Réouverture de conversation | Bande étroite sur le bord droit lorsque le panneau est masqué ; commande à nom accessible, sans bouton principal flottant ni notification inventée. | Masqué ; focus ; restauration sans envoi |
| cp35 | Diff Git de relecture | Fichiers sources en cartes dépliables, lignes et gouttières +/−, ajouts sur `diff-add-bg`, retraits sur `diff-del-bg`, texte `ink` sans retrait barré. Liste fidèle au manifeste ; source brute complète accessible, y compris les parties non structurées. L’affichage ne réinterprète pas le diff comme une proposition Markdown. | Index relu ; commit approuvé ; cumul ; périmé ; incomplet ; vide confirmé ; indisponible |
| cp36 | Activité de l’accueil | Trois tuiles, petits histogrammes et bande de 60 jours ; chiffres en `mono`, période et portée lisibles. « Vos conversations », « Commits », « Artefacts produits » reposent sur leurs sources distinctes. | Connu, y compris zéro réel ; attente ; indisponible ; disponibilité partielle |
| cp37 | Agents et carte de méthode | Portraits des rôles installés et détails consultables ; documents vivants dans une bande, autres types dans une carte Connaissance/Livraison ; type choisi et voisins mis en évidence, flèches de schéma, cycle de vie et conditions réels. | Sélection ; focus ; attente ; absence déclarée ; erreur ; aucune relation vers soi-même dans la carte |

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
| Réserver le sens d’erreur à `blocked` ; distinguer les ajouts/retraits du diff par couleur et marque textuelle | Un jugement de qualité sur une suppression, ou la couleur seule pour distinguer les changements |
| Ne jamais employer le jaune pour un statut `[document]` (même copie, section Color) | Un statut en `sun` ou en `sun-tint` |
| Séparer par un filet `line` ou un panneau `surface` | Une ombre, un dégradé, un halo `[document]` (Principles) |
| Tracer l'anneau creux de la pastille « À venir » par une bordure | L'ombre interne que le code du design system emploie pour cet anneau |
| Une seule chose mise en valeur par écran : le nœud ou la ligne de l'artefact lu | Plusieurs surlignages en concurrence |
| Des icônes en traits de 1,5 px | Une icône pleine, un émoji, un dessin en trois dimensions |
| Les nombres, ID et libellés en `mono`, les titres en `display`, le reste en `sans` | Mélanger les trois familles dans une même phrase |
| Écrire un format français : virgule décimale, milliers groupés par une espace insécable (`12 480`), espace insécable avant `:`, `;`, `?`, `!` et dans les « guillemets » ; les dates s'écrivent JJ/MM/AAAA (`experience#d7`) | Une espace fine U+202F, absente de Hanken Grotesk et de JetBrains Mono `[document]` (Locale) |
| **« Vu partout » et « basique » : proposition `[hypothèse]` (`design#d9`) que le product owner corrige en nommant ce qu'il refuse** | |
| Les trois polices du design system, chargées par le front (`design#d11`) | La police par défaut du navigateur, ses liens bleus soulignés, ses titres en gras |
| Une pastille de statut pressée en `navy-tint`, les statuts groupés par famille avec leur compte (cp1, cp15) | Une rangée de boutons tous identiques, sans groupe ni hiérarchie, dont le pressé est un bloc plein sombre |
| Des comptes alignés en `mono`, avec leurs pastilles (cp15) | Des comptes écrits comme les lignes d'un journal (`accepted : 35`) |
| La case à cocher cp22, dans les tokens du design system | La case à cocher bleue du navigateur |
| Un message d'état cp8 pour toute route, y compris une route inconnue | Une page blanche |
| Le corps rendu pour lire ; un diff Git identifié pour relire les changements de l'agent (cp35) | Une proposition confondue avec le contenu intégré, ou un diff sans indication de sa portée |
| Le texte rendu comme vue principale, avec Liens, Historique et Journal dans sa barre de vues | Une accumulation de blocs techniques avant ou après le document |
| Un panneau `surface` avec un filet `hairline` `line` (cp4, cp18) | Une carte avec une ombre portée |
| Un arbre à gauche avec les trois sections et des titres lisibles (cp31, `design#d14`) | Une barre latérale d'icônes sans libellé |
| Le bouton principal `sun` avec un verbe, un seul par vue (cp17) | Le bouton principal bleu par défaut d'une bibliothèque de composants |
| Un message d'état en place, dans le panneau ou la ligne concernés (cp8) | Une pile de notifications qui s'empilent dans un coin |
| Le message d'un agent en texte, sans fond, sous son auteur (cp19) | Une bulle de messagerie colorée avec un avatar rond |
| Le contenu attendu annoncé en place par un squelette aux dimensions qu'il aura, avec la phrase « Chargement… » pour le lecteur d'écran (cp29, `design#d12`) | Une roue qui tourne au milieu de la page vide |
| Lire un artefact dans sa page, ou en panneau à côté de l'artefact lu (cp4, cp18) | Une fenêtre modale pour lire un artefact ou un changement |

## Décisions

- **d1** · 2026-10-20 · agf-studio emploie le design system « Agentic Factory » à la place du design system de l'entreprise (Propulsion), à titre d'exception ; le design est réécrit sur lui le 2026-10-20 et ne reprend plus les tokens du code hérité. Décision du product owner, [déclaré].
  - Raison : Décision 8 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, src-001) : le design system de l'entreprise est déclaré obligatoire pour toute UI par ck:6-developpement-frontend-angular@7599d1c [document], et le product owner l'écarte pour ce produit ; la copie du design system est dans src-005 [document]. Cette décision répond à design#q1. Ce qu'on abandonne : la conformité au design system imposé de l'entreprise et la continuité avec les tokens du code hérité. Les lignes cp1 à cp28 de l'ancienne direction ne sont pas reprises ; la numérotation cp1… recommence pour les composants d'agf-studio, qu'aucun ticket ne cite encore. La date de revue de l'exception n'est pas donnée : elle est une question ouverte.
  - Alternatives écartées : Propulsion 8.1.0, le design system de l'entreprise : écarté par le product owner. Les tokens du code hérité (Material 3) : écartés, le code n'est plus la source du design.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Le design passe à la plateforme : douze composants s'ajoutent (cp17 à cp28 : bouton principal, panneau et message de conversation, agent qui travaille, champ de saisie, case à cocher, étape du setup, progression, ligne de conversation, relecture, choix des repositories, inviter un membre), cp11 et cp12 deviennent le sélecteur et la navigation de l'espace ; le bouton principal sun sert à « OK » et à la connexion, la barre de progression du design system et le photon servent à la seule progression de l'espace, l'illustration d'agent montre l'agent qui travaille ; ce que le design system ne définit pas est composé de ses tokens et marqué [hypothèse].
  - Raison : experience#d3 et les écrans sc-010 à sc-016 ; le design system « Agentic Factory » définit le bouton principal, la barre de progression et l'illustration d'agent [document] (src-005, sections Buttons, StreamRow, Illustration), mais ni champ, ni case à cocher, ni message, ni chargement (design#q15, design#q20, design#q21).
  - Décidé par : UX Designer
- **d3** · 2026-10-21 · L'exception au design system de l'entreprise (design#d1) est revue le 2027-01-31 `[déclaré]` (product owner d'agf-studio, 2026-10-21)
  - Raison : Réponse à design#q7 : la convention de la méthode veut une date « À revoir le » sur une exception, et aucune source n'en donnait
  - À revoir le : 2027-01-31
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d4** · 2026-10-21 · Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : le tag de frontmatter a un coin de 4 px (`radius-sm`) et la pastille de statut un coin en pilule (`radius-full`) `[observé]` (agf-studio-front:src/app/artifacts/artifact-page.component.css, `.tag` ; agf-studio-front:src/app/artifacts/status-badge.component.css, `.badge`)
  - Raison : Réponse à design#q8 : le design system donnait radius-sm aux badges dans son tableau de rayons et radius-full aux pastilles de statut dans son code ; le build a retenu radius-sm pour le tag, comme cp2
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d5** · 2026-10-21 · Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : le texte d'une pastille de statut est la valeur du statut telle que la méthode l'écrit (`in-progress`, `active`), mise en capitales par le style et non dans le texte, et le nom accessible de la pastille dit « Statut : » suivi de cette valeur `[observé]` (agf-studio-front:src/app/artifacts/status-badge.component.ts ; agf-studio-front:src/app/artifacts/status-badge.component.css, `text-transform: uppercase` ; agf-studio-front:src/app/artifacts/artifact-list.component.html, même valeur dans la liste)
  - Raison : Réponse à design#q9 : le product owner parlait de « actif, encore en cours », le glossaire de la méthode garde les statuts en anglais et le design system veut un mot toujours écrit ; le build a retenu la valeur de la méthode, comme cp1
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d6** · 2026-10-21 · Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : le corps d'un artefact se rend ainsi `[observé]` — le `h1` de la page est le titre de l'artefact, donc `#` du corps devient `h2`, `##` devient `h3`, jusqu'à `h6` (agf-studio-front:src/app/artifacts/markdown.ts) ; la mesure de lecture est de 72 caractères, `h2` a une marge haute de 24 px, un bloc de code est sur `surface` avec un filet `line` et `radius-md`, le code en ligne est en 14 px sur `surface`, une table a ses bordures `line` et un remplissage de 4 px sur 8 px, un lien est en `navy` (agf-studio-front:src/app/artifacts/artifact-page.component.css, `.body`) ; les titres de niveau 3 à 6, les citations et les listes gardent le style par défaut du navigateur, et le HTML brut du corps s'affiche comme du texte (agf-studio-front:src/app/artifacts/markdown.ts)
  - Raison : Réponse à design#q14 : cp9 rendait ce que le design system couvre et laissait le reste sans style ; le build a livré ce rendu, avec le décalage des niveaux de titre que cp9 ne disait pas
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d7** · 2026-10-21 · Le design d'agf-studio porte l'intention du product owner : « tout doit être fluide, clair et soigné », un produit qui paraît « moderne, vraiment moderne » parce qu'il offre une nouvelle façon de travailler, et qui ne tombe pas dans « l'apparence basique, vue partout » `[déclaré]` (product owner d'agf-studio, 2026-10-21, src-003) ; les principes de design et la liste « vu partout » écrits dans « Marque et style » et « À faire, à éviter » sont des propositions `[hypothèse]` en attente de la confirmation du product owner (design#q22), avec le mouvement (design#q23), la signature (design#q24) et l'écart au design system (design#q25) ; le mode sombre reste dans design#q17
  - Raison : Le product owner a nommé quatre qualités et un refus, pas les moyens : les principes et la liste « vu partout » sont l'analyse de la coordination et de l'UX Designer, à confirmer ; rien n'est tranché au-delà de l'intention elle-même
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d8** · 2026-10-23 · Le design ajoute six principes à ceux de design#d7, tirés de l'audit de l'interface construite `[observé]` (src-009, 2026-10-23) et écrits dans « Marque et style » `[hypothèse]` : charger le système avant de dessiner quoi que ce soit (un fichier de tokens et les trois polices, aucune valeur écrite en dur dans un composant) ; les chiffres d'abord, en `mono` ; la structure par filets et panneaux, avec `space-lg` entre groupes et `space-xl` entre sections ; un seul composant par chose (une pastille, un message d'état, une ligne d'artefact pour tous les écrans) ; lire comme de la prose, jamais comme une source (le diff et le corps d'un artefact se rendent, on n'y voit ni markdown ni syntaxe de git) ; chaque état dessiné en place, avec une phrase et une sortie, y compris l'écran d'une route inconnue. Le principe « le texte de l'artefact est l'interface » et celui d'un seul élément fort par écran sont déjà écrits et ne sont pas repris.
  - Raison : Le product owner a jugé l'interface « horrible » (2026-10-23, src-009) ; l'audit montre que le front n'applique qu'environ 5 % du design et en tire huit principes, dont deux étaient déjà dans le design. Ce qui renverserait cette décision : le product owner écarte l'un de ces principes en répondant à design#q24 ou à design#q25, ou un écran livré qui les respecte reste jugé laid par lui, ce qui dirait que le défaut est ailleurs que dans l'application du design.
  - Alternatives écartées : Ne rien ajouter et laisser les principes de design#d7 : écarté, ils ne disent ni où se tient le système chargé, ni le rythme, ni le diff lu comme du texte, qui sont les défauts constatés.
  - Décidé par : UX Designer
- **d9** · 2026-10-23 · Réponse à design#q22 `[hypothèse]` : les six principes de design#d7 sont gardés tels qu'écrits, et la liste « vu partout » de « À faire, à éviter » reçoit ce que l'audit montre `[observé]` (src-009) : la police par défaut du navigateur et ses liens bleus soulignés ; une rangée de boutons tous identiques, sans groupe ni hiérarchie ; des comptes écrits en texte brut comme un journal ; la case à cocher bleue du navigateur ; une page blanche pour une route inconnue ; du markdown ou de la syntaxe de git à l'écran. Chaque ligne s'écrit « à faire » et « à éviter » dans la table.
  - Raison : Le product owner n'a nommé ni ce qu'il juge « vu partout » ni ce qui ferait la différence (design#d7) ; ce que l'audit montre est le seul constat sur l'interface livrée, et il vise le « basique » plus que le « vu partout » : la liste de design#d7 en reste la part voulue. Ce qui renverserait la décision : le product owner nomme autre chose, auquel cas ses mots remplacent cette liste.
  - Décidé par : UX Designer
- **d10** · 2026-10-23 · Réponse à design#q19 `[hypothèse]` : le front construit ses composants sur les classes et les tokens du design system « Agentic Factory », sans bibliothèque de composants ; le front n'a pas Angular Material dans ses dépendances `[observé]` (agf-studio-front:package.json), donc il n'y a rien à retirer, et l'Angular CDK reste réservé au comportement (overlay, accessibilité, défilement), comme adr-001 l'a décidé. Le fichier de tokens du front, `tokens.css`, est écrit par la construction à partir des tableaux de ce design et de src-005 : une variable CSS par token, au nom du design system précédé de `--` (`--ink`, `--surface`, `--space-md`, `--radius-md`, `--hairline`, `--text-h1`, `--font-display`), les noms de variables de src-005 (sections Type, Spacing, Radius) faisant foi ; aucune valeur de couleur, de taille, d'espacement ou de rayon n'est écrite hors de ce fichier.
  - Raison : adr-001 (accepté) décide les classes du design system et le CDK pour le comportement ; DESIGN et src-005 décrivent les composants (cp1 à cp28, StatusBadge, KpiTile, boutons), ce qui rend une bibliothèque de composants inutile. La part de la question sur qui écrit tokens.css n'était dite nulle part. Ce qui renverserait la décision : un composant d'accessibilité complexe (liste de choix, fenêtre) que le CDK ne couvre pas et qu'une bibliothèque donnerait à moindre coût, ou l'Architect qui en décide autrement dans une décision d'architecture.
  - Alternatives écartées : Angular Material thémé avec les tokens : écarté, il reprend ombres, rayons et formulaires contre design#cp21 et la règle sans ombre ; l'Angular CDK retiré aussi : écarté par adr-001.
  - Décidé par : UX Designer
- **d11** · 2026-10-23 · Réponse à design#q18 `[hypothèse]` : le front sert lui-même, sans chargement tiers, trois fichiers de police variables au format woff2 pour les trois familles de src-005 (section Font files) : `BricolageGrotesque-Variable.woff2`, `HankenGrotesk-Variable.woff2` et `JetBrainsMono-Variable.woff2`, sous `public/fonts/` avec le fichier de licence de chaque police (adr-001), déclarés par des règles `@font-face` du fichier de tokens. Les trois polices sont sous licence SIL Open Font License 1.1 `[observé]` (fichiers OFL.txt lus le 2026-10-23 : Bricolage Grotesque, © 2022 The Bricolage Grotesque Project Authors, github.com/ateliertriay/bricolage ; Hanken Grotesk, © 2021 The Hanken Grotesk Project Authors, github.com/marcologous/hanken-grotesk ; JetBrains Mono, © 2020 The JetBrains Mono Project Authors, github.com/JetBrains/JetBrainsMono) ; la licence autorise l'usage et la redistribution de la police avec une application, à condition de garder la notice et la licence avec les fichiers.
  - Raison : La copie du design system nomme les trois fichiers mais ne les contient pas, et ne disait pas leur licence (design#q18) ; la licence est celle que publient les dépôts d'origine. Ce qui renverserait la décision : un fichier de police du design system de la factory dont la licence diffère de celle du dépôt d'origine, ou une politique de l'entreprise qui interdit l'OFL (non documentée dans les contraintes d'entreprise `[observé]`, agf-method/company-knowledge, aucune entrée sur les polices) ; adr-001 et architecture#q20 restent à l'Architect pour la vérification des fichiers obtenus.
  - Décidé par : UX Designer
- **d12** · 2026-10-23 · Réponse partielle à design#q15 `[hypothèse]` : le chargement se dessine par un squelette (cp29) et la liste d'artefacts par des groupes repliables (cp30) ; les champs, listes de choix, infobulles, onglets, pagination, fenêtres et messages brefs restent à définir au premier écran qui en exige. cp29 et cp30 sont ajoutés aux composants.
  - Raison : Le changement 9 de l'audit (le chargement est un texte « Chargement… » sans forme) et le changement 5 (308 artefacts en une page de 22 000 px) ont besoin de ces deux composants ; aucune source ne les définit. Ce qui renverserait la décision : une mesure de Cumulative Layout Shift (req-037) au-dessus de 0,1 avec le squelette, ou le product owner qui veut un mouvement dans le squelette ou une pagination à la place des groupes.
  - Décidé par : UX Designer
- **d14** · 2026-10-29 · [déclaré] La cible visuelle répartit l’espace entre un arbre à gauche, les artefacts à onglets au centre et le panneau de conversation à droite, avec possibilité de masquer puis rouvrir les deux derniers panneaux. La navigation distingue Méthode, Product Knowledge et Product Delivery et rend la recherche accessible. Un accès en bas à droite permet de rouvrir le panneau de conversation masqué. Cette composition remplace l’hypothèse sans barre latérale ; la marque et les tokens existants sont conservés. Les dimensions, l’apparence des nouveaux contrôles et leur disposition détaillée restent à concevoir.
  - Raison : Direction et comportement choisis par le product owner le 2026-10-29 pour retrouver les artefacts et garder le fil du travail avec l’agent. Aucun nouveau token ni dimension n’a été choisi pendant cette séance.
  - Remplace : design#d13
  - Décidé par : product owner d’agf-studio
_5 décisions remplacées, voir l'historique._

- **d15** · 2026-10-29 · [déclaré] La relecture des changements de l’agent (sc-014, cp26) présente un diff Git des fichiers sources ; le markdown, les ajouts et les suppressions y sont visibles. La règle de prose rendue reste celle de la lecture normale des artefacts (sc-004). Les règles antérieures interdisant toute syntaxe Git dans la relecture ne s’appliquent plus à sc-014 ; le comportement de l’historique sc-006 reste à réconcilier avec req-025 avant de le modifier. Le diff de relecture s’appuie sur les commits existants, sans format de proposition propre au produit.
  - Raison : Préférence explicite du product owner le 2026-10-29 : conserver le côté git diff et committer après chaque change. Cette précision porte sur la relecture étudiée dans cette séance, sans changer les tokens de marque ni choisir une bibliothèque de diff.
  - Décidé par : product owner d’agf-studio
- **d16** · 2026-10-29 · [déclaré] cp31, cp32 et cp33 réutilisent les composants et tokens existants pour la tranche navigation ; cp34 est un bouton fixe sans notification ; cp35 montre un diff source unifié dans ftr-011. Le choix de bibliothèque du visualiseur reste à faire avant cette dernière tranche.
  - Raison : Mission 01 : choix ordinaires délégués ; aucune nouvelle fondation graphique ni nouvelle valeur de token.
  - Décidé par : UX et produit, délégation du product owner
- **d17** · 2026-10-29 · [déclaré] Pour la cible d’accueil ftr-013, l’identité et le travail à reprendre précèdent cp15 ; une seule action principale, comptes de groupes informatifs et filtre par statut conservé. La photo guide la hiérarchie, sans reprendre ses chiffres ni sa marque.
  - Raison : La tranche navigation reste inchangée. Le vocabulaire et les tokens existants suffisent ; aucun tableau de bord ou composant de chat supplémentaire.
  - Décidé par : UX designer
- **d19** · 2026-10-29 · [déclaré] Les artefacts dont le type installé porte id_rule=living (architecture, design, experience, prd, product-glossary) sont des feuilles directement sous leur racine Product Knowledge ou Product Delivery déterminée par sourcePath, sans groupe de type ni dossier intermédiaire propre à ces feuilles. Leur libellé conserve la casse du nom de fichier source : ARCHITECTURE, DESIGN, EXPERIENCE, PRD, PRODUCT-GLOSSARY dans ce vault. Il ne se déduit pas en mettant la clé canonique en minuscules. Un type non living garde son regroupement par type et dossiers, même s’il ne contient qu’un artefact. Aucun fichier n’est déplacé ou renommé et aucune clé canonique ne change. Le corps Markdown rendu occupe la largeur réellement disponible dans le panneau de lecture, après ses espacements et la place des liens et du graphe associés. La limite de 72 caractères ne s’applique plus à ce lecteur ; élargir seulement sa coque en gardant le corps étroit ne satisfait pas cette direction. Les liens associés et le graphe restent accessibles et conservent leur rôle.
  - Raison : Direction explicite du product owner, complément de mission 24 ; frontend28 réalise cet ajustement après frontend25. Supplante seulement le regroupement générique des types living et la restriction 72 caractères du lecteur courant, sans nouvelle fonctionnalité ni modification des décisions de collaboration.
  - Décidé par : UX designer et produit, instruction du product owner
- **d21** · 2026-10-29 · Direction utilisateur mission 44 : arbre des dossiers sourcePath réels, sans groupes synthétiques par type ; requirements avec capabilities, stories avec features. Les cinq living restent directement à la racine et conservent la casse du fichier source. Masquer la seconde ligne de clé seulement si le libellé égale la clé sans tenir compte de la casse. Onglets compacts, fermeture attachée à l’onglet, liste et masquage attachés à leur barre, avec conservation d’état et clavier. Ce choix supersède les anciennes indications génériques de regroupement pour le lecteur courant ; les décisions historiques ne sont pas réécrites.
  - Raison : [déclaré] Dernière direction utilisateur, implémentation réservée à frontend42/42a ; gauche/footer/24-16 conservés. sc-006#q1 reste proposition non adoptée.
  - Décidé par : UX designer, auteur mission 44
- **d22** · 2026-10-29 · Amendement47 : cp26/cp35 montrent le diff natif de l’index avant Valider et enregistrer le commit ; Terminer et publier reste distinct et confirme la publication distante. Le petit graphe interactif devient la vue principale des liens à gauche : cercles, déplacement de voisins, zoom/pan/recentrage, connexions au survol/focus ; listes natives en complément dépliable. Aucun choix de bibliothèque ni quatrième colonne.
  - Raison : [déclaré] But utilisateur et demande de petit graph dynamique comme Obsidian ; [document] https://obsidian.md/help/plugins/graph, cercles/liens, survol, ouverture, zoom et déplacement. L’implémentation front32a reste à son propriétaire.
  - Décidé par : UX designer, auteur mission47

- **d25** · 2026-11-03 · [déclaré] L’alignement demandé sur la maquette porte désormais sur la coque, l’accueil, la conversation, le lecteur et la relecture, au-delà des seuls tokens. [observé] Le front 4140e0b présente le rail chaud, le fil et le compositeur centrés à 760 px au plus, le lecteur élargi à 104ch, les paragraphes larges justifiés, la coloration sûre du code, les vues d’artefact et l’activité réelle. Les composants cp4 à cp37 décrivent les écarts livrés ; les comportements non observés, humeurs d’agents et traces d’outils ne sont pas déclarés disponibles.
  - Raison : Demandes explicites du product owner de rapprocher l’interface de la maquette puis d’élargir/justifier le Markdown, de colorer le code, de rendre les références navigables et d’afficher le journal directement. Référence de composition src-010, revue src-013 ; code et vérifications isolées du front 4140e0b. Remplace le constat de portage limité aux tokens, sans acceptation générale ni transition de statut.
  - Remplace : design#d23
  - Décidé par : UX designer, réconciliation des demandes du product owner
- **d26** · 2026-11-03 · [déclaré] Les relations d’un artefact quittent la navigation pour la vue Liens du même lecteur. Contenu, Propriétés, Liens, Historique et Journal partagent titre et onglet ; Journal montre directement sa frise, Historique ses versions et sa comparaison. Le corps est centré et plafonné à 104ch sans colonne de liens réservée. Le support reste le navigateur sur poste de travail : clavier, focus, redimensionnement et conservation du contexte sont requis, sans nouvelle largeur minimale ni support mobile.
  - Raison : Demande explicite du product owner de déplacer les liens dans l’artefact et d’afficher Journal/Historique dans le lecteur, puis observation du front 4140e0b. Les garanties de prd#d52 et l’absence de quatrième colonne sont conservées ; l’ancienne position et le journal replié sont archivés.
  - Remplace : design#d24
  - Décidé par : UX designer, réconciliation des demandes du product owner
- **d27** · 2026-11-03 · [observé] La relecture durable présente des cartes de fichiers sources, des gouttières +/− et le diff source complet ; la liste reste celle du manifeste. Ajouts et retraits emploient les fonds vert/rouge de la maquette et ne portent aucun jugement métier. Le diff source n’utilise pas le barré ; l’historique de mots le conserve pour les retraits, avec annonces textuelles. L’identité de la revue, son intégralité et les gardes d’accord exact restent inchangées.
  - Raison : Alignement demandé sur la maquette (src-010, src-013), réalisé et vérifié au front 4140e0b. Le lecteur durable conserve les parties non structurées et le texte source original ; l’historique ne perd pas le sens des retraits au profit de la seule couleur.
  - Remplace : design#d18
  - Décidé par : UX designer, réconciliation des demandes du product owner
- **d28** · 2026-11-06 · [hypothèse] Réponse aux points laissés ouverts par src-013 §5 et §9.4 : le bouton `sun` est réservé à « OK », « Valider » et à la connexion (design#d2) ; les statuts s'écrivent tels que la méthode les écrit (design#d5) ; le lecteur est à 104ch (design#d26) ; aucune ombre portée dans l'application, les anneaux `inset` d'un filet restent des filets ; le message d'un membre est sur `background`, celui d'un agent sans fond (cp19) ; les rampes de graphiques prennent les tokens `chart-*` du design system ; les portraits d'agents restent ceux livrés.
  - Raison : Le coordinateur répond aux points ouverts de la comparaison avec la maquette (src-013) pour que les constructions de la vague partent d'une règle écrite, sous délégation du product owner.
  - Décidé par : ux designer, sous délégation du product owner, 2026-11-06
- **d29** · 2026-11-06 · [hypothèse] Les tailles : toute taille, tout espacement et tout rayon d'un composant vient de `tokens.css` ; les tokens de mise en page portent un nom de rôle repris de la maquette (`--rail-w`, `--pane-head-h`, `--row-h`, `--strip-w`, `--icon-btn` et ceux que la construction ajoute) ; une valeur hors échelle se compose des tokens par `calc` ; les points de rupture des `@media` restent des littéraux, car une propriété CSS n'y est pas admise ; un contrôle du gate lint du front le vérifie.
  - Raison : Prolonge design#d10 (aucune valeur en dur hors du fichier de tokens) et donne à bug-008 une règle vérifiable par la machine.
  - Décidé par : ux designer, sous délégation du product owner, 2026-11-06
- **d30** · 2026-11-06 · [hypothèse] Mermaid : le front embarque le moteur mermaid comme un fragment chargé à la demande, servi par l'application sans CDN (même règle que design#d11), avec un thème calculé depuis les tokens et la source du diagramme accessible sous un repli. Décision à relire par l'Architect (dépendance ajoutée).
  - Raison : La maquette dessine les blocs mermaid des corps d'artefacts ; le chargement à la demande garde le bundle initial inchangé et la règle sans chargement tiers.
  - Décidé par : ux designer, sous délégation du product owner, 2026-11-06
- **d31** · 2026-11-06 · [hypothèse] Raccourcis : ⌘K recherche, ⌘B navigation, ⌘J conversation, ⌘\ lecture, ⌘⇧←/→ onglets, ⌘⌫ ferme l'onglet, `?` la feuille des raccourcis, Échap ferme. Aucune nouvelle conversation par ⌘N (réservé par les navigateurs) ni par ⌘⇧O tant que le product owner n'a pas tranché. Les indications se montrent en `kbd` dans le rail et en infobulle ailleurs. Réponse partielle à design#q15.
  - Raison : La maquette indique les raccourcis à l'écran ; ⌘N est réservé par Chrome et Edge (src-013 §8.9).
  - Décidé par : ux designer, sous délégation du product owner, 2026-11-06
- **d32** · 2026-11-06 · [hypothèse] Suites de la vague maquette, pour le product owner. 1) Vocabulaire des états de conversation : le menu du panneau écrit « En cours / À relire / Publiée / Abandonnée / Indisponible » et la page de sty-136 écrit les cinq libellés de la story ; un seul doit l'emporter. 2) Raccourcis (design#d31) : ⌘\ demande Option ou AltGr sur les claviers français et l'écouteur rejette altKey ; palette ouverte, le point d'interrogation empile la feuille et les raccourcis des panneaux agissent derrière elle ; à trancher. 3) Passage visuel sur les trois plus grands écrans après les arrondis de bug-008 (aucune comparaison de captures n'a été faite). 4) Quand DESIGN.md est modifié ensuite : lister dans sa table de tokens le --sheet-max-w et les 51 tokens de rôle ajoutés par bug-008.
  - Raison : Ces points sont apparus à la clôture des cinq tickets de la vague et ne sont pas tranchables par les builders ; le product owner décide, le UX designer les consigne.
  - Décidé par : ux designer (délégation du product owner, 2026-11-06)
- **d33** · 2026-11-06 · [hypothèse] (1) Les états d'une conversation s'écrivent partout avec les cinq libellés de sty-136#c1 (req-053#ac1) ; le menu du panneau s'aligne (sty-140#c1). (2) Le journal des décisions reste une vue du lecteur, comme dans la maquette (design#d26 tient ; l'écart noté par src-013 n'en est pas un). (3) Les portraits d'agents restent un fichier par rôle, comme la maquette (`agents/<id>.svg`) ; ses huit humeurs ne sont pas utilisées par elle et ne sont pas portées. (4) Les questions de design#d31 : ⌘\ reste tel quel sur les claviers français ; la feuille des raccourcis s'empile sur la palette sans changement.
  - Raison : Validé par le product owner le 2026-11-06 (« ok with the rest »).
  - Décidé par : ux designer, sous délégation du product owner, 2026-11-06
- **d34** · 2026-11-06 · Suites de la vague 2 à trancher par le product owner. [hypothèse] (1) Le comportement du guide sur un sondage en échec (sty-138). (2) Les jetons du mode environnement de l'étape connexions (sty-137). (3) Les tokens de type `--sheet-max-w` et les cinq couleurs d'état du rail sont à lister dans la table des tokens de DESIGN à sa prochaine édition. (4) La mise en page du guide (liste ordonnée de quatre lignes, la ligne ouverte développée) est celle du builder, à réconcilier avec un futur prototype de sc-012.
  - Raison : Consigner ce que la vague 2 laisse ouvert pour le design.
  - Décidé par : ux designer (délégation du product owner, 2026-11-06)
- **d35** · 2026-11-06 · [hypothèse] L'étape « repositories liés » du guide (sc-012 st15 à st34) est une liste dans l'étape ouverte, une ligne par repository déclaré : nom, rôle s'il est connu, marque liée ou bouton « Lier », bouton « Délier » quand le repository est lié ; les phrases de st16 à st20, st29 et st34 sont reprises telles quelles ; un échec de relecture (st27) se dit sur la ligne, qui reste liée ; la liste se relit toutes les 5 s pendant un clonage ; rien n'est montré des branches principales (st33). À réconcilier avec un futur prototype de sc-012.
  - Raison : Conception de l'étape à partir de sc-012, pour sty-144.
  - Décidé par : ux designer (délégation du product owner, 2026-11-06)
- **d36** · 2026-11-06 · [hypothèse] L'étape « repositories liés » telle que construite (liste dans l'étape ouverte, boutons par ligne, phrases de design#d35) est la référence tant qu'aucun prototype de sc-012 n'existe. La phrase `detail` du 422 des fusions back mêle deux causes (`code-repository-not-declared` et `code-token-missing`) : le front les distingue par le `code` ; une seule formulation par cause est à décider quand les titres du back seront relus. La ligne « La liste des repositories est indisponible pour le moment. » est celle du builder.
  - Raison : Fixe la référence de l'étape des repositories après sty-142, sty-144 et sty-146.
  - Décidé par : ux designer

## Questions ouvertes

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
- **q15** · 2026-10-20 · open · Comment se présentent les champs, les listes de choix, les infobulles, les onglets, la pagination, les fenêtres et les messages brefs, que le design system ne définit pas ? Aucun écran de la première version n'en exige tant que la liste n'a ni recherche ni filtre (req-015, Hors périmètre) ; leur ombre éventuelle, interdite par le design system, est à trancher avec eux.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse partielle : design#d12
- **q17** · 2026-10-20 · open · Où paraissent le logo Bpifrance et le lockup « Agentic Factory » avec le photon dans l'en-tête d'une application web, le style display et les illustrations d'agents ont-ils une place dans agf-studio, et faut-il un mode sombre ? Le design system décrit des présentations et des pages de feuille de route, pas une application ; il n'a pas de mode sombre.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q20** · 2026-10-20 · open · Comment se présentent les messages d'une conversation, que le design system ne définit pas : largeur maximale d'un message (les pratiques courantes la bornent autour de 560 px pour garder les longues réponses lisibles [document], design system de Toyota), distinction entre un message de membre et un message d'agent sans couleur de statut, place de l'auteur ? cp19 pose un message de membre sur background et un message d'agent sans fond [hypothèse].
  - Posée par : UX Designer
  - Responsable : UX Designer
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q21** · 2026-10-20 · open · Comment se dessine une case à cocher, que le design system ne définit pas ? cp22 la compose de ses tokens (carré de 16 px, bordure line-strong, radius-sm, ✓ en ink) [hypothèse] ; la taille de 16 px ne vient d'aucune source.
  - Posée par : UX Designer
  - Responsable : UX Designer
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q23** · 2026-10-21 · open · Le produit emploie-t-il des transitions, de quelle durée, et respecte-t-il `prefers-reduced-motion` ? Le design system ne définit aucun mouvement et interdit d'animer le photon [document] ; « fluide » ne dit pas ce qui bouge. Proposition : des transitions courtes, de 150 ms pour un survol ou un focus et de 200 ms au plus pour l'arrivée d'un panneau ou d'un changement proposé, sans rebond ni effet de décor ; aucune animation du photon ; la préférence `prefers-reduced-motion` coupe toute transition, le contenu apparaît alors sans mouvement ; le texte d'une réponse de l'agent s'allonge sans autre animation [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q24** · 2026-10-21 · open · Quels éléments font la signature d'agf-studio, ce qui le rend reconnaissable et le distingue de l'apparence basique : le graphe, le photon sur l'agent, le diff en ligne lu comme de la prose, ou un autre ? Le product owner refuse l'apparence « vue partout » sans nommer ce qui fait la différence. Proposition : deux signatures, le diff en ligne dans le texte même de l'artefact, sans signe de code (cp6, req-025#ac2), et l'agent représenté par le photon et l'illustration d'agent du design system (cp20), jamais par une bulle de messagerie ; le graphe reste un outil de lecture calme, sans effet [hypothèse]. À rapprocher de design#q17 (illustrations, lockup) et de design#q11 (marque des types).
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q25** · 2026-10-21 · open · Jusqu'où agf-studio peut-il s'écarter des composants du design system « Agentic Factory », pensés pour des décks et un site de feuille de route (ligne de flux, tuile d'indicateur, nœud d'architecture), pour devenir une application ? Aujourd'hui le design compose ce qui manque (cp17 à cp28) à partir des tokens et le marque [hypothèse]. Proposition : garder tous les tokens et les quatre principes du design system, composer les composants d'application à partir d'eux et les consigner par design#q15, design#q20 et design#q21 ; tout écart à un token ou à un principe (une ombre, une couleur, un état) devient une exception enregistrée en décision avec une date « À revoir le », comme design#d1 et design#d3 [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q26** · 2026-10-29 · open · Quelle composition visuelle pour les trois zones, l’arbre cp31, les onglets cp32, la recherche cp33 et l’accès de réouverture du panneau de conversation cp34 ? Définir leurs largeurs, contrôles et états avec les tokens existants, sans réintroduire un fichier lu déconnecté du sujet du panneau de conversation. Préciser aussi la place du graphe local, de l’historique et de la relecture ; design#q15 et design#q16 restent pertinents.
  - Posée par : UX Designer
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse partielle : design#d15, design#d20
