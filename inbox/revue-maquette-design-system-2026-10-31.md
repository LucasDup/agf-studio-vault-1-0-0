# Revue de la maquette agf-studio face au design system Agentic Factory · 2026-10-31

Document source déposé dans l'inbox le 2026-10-31, après la séance de revue écran par écran (`inbox/revue-app-agf-studio-2026-10-31.md`).
Il examine la maquette cliquable retenue (`revue-app-agf-studio-2026-10-31/maquette/index.html`) sous trois angles demandés par le product owner : la conformité au design system « Agentic Factory » (`src-005`, copie dans `inbox/design-system-agentic-factory.md`), ce que le design system devrait gagner pour servir une application, et l'expérience d'usage.
Ce qui est vu sur la maquette est `[observé]` ; ce que le design system ou le vault dit est `[document]` ; ce qui est proposé est `[hypothèse]`, à trancher par le product owner.

Conditions : maquette servie en local, Chrome, 1440 × 900, tous les écrans ouverts (accueil, PRD et ses cinq sous-onglets, feature ftr-002 et story sty-020, conversation « Passer ftr-011 à ready », relecture, liste des conversations, les quatre pages Méthode, menu de l'espace, mention `@`, rail replié, états « espace introuvable », « jeton refusé », « connexion perdue »). Feuille de style lue en entier (lignes 7 à 839), scripts lus pour la coque, l'accueil, la page d'un artefact et les liens.

## 1. Ce que la maquette fait déjà bien

- Les trois polices du design system sont servies en local (`woff2` variables, `font-display: swap`) et tenues à leur rôle : Bricolage Grotesque pour les titres, Hanken Grotesk pour la lecture, JetBrains Mono pour les ID, libellés et chiffres `[observé]`.
- Fond blanc, panneaux `surface`, texte `ink`, filets `line` : l'impression de calme voulue par `design` est là. La hiérarchie « titre, ligne de méta, sous-onglets, corps » de la page d'un artefact est cohérente et répond aux remarques du 2026-10-31.
- Les états sont dessinés en place et en une phrase (« L'espace « zzz » ne s'ouvre pas : son dossier est introuvable. », « Aucun artefact ne correspond à … »), la coque reste `[observé]` ; conforme à cp8 et à `experience` (Ton et formulations).
- Locale : dates JJ/MM/AAAA, nombres `fr-FR`, vrai signe moins (`−5`), espaces avant `:` et `?`, noms d'outils et d'agents en `code` `[observé]`.
- Icônes en traits de 1,5 px, aucun émoji dans l'interface, le focus visible est l'anneau `navy` de 2 px du design system, `prefers-reduced-motion` coupe les transitions `[observé]`.
- Le rendu du corps est une vraie lecture : gherkin en scénarios, mermaid dessiné, ID vivants avec aperçu au survol, marques `[déclaré]`/`[hypothèse]` en petites étiquettes ; la relecture ressemble à git sans montrer de syntaxe git `[observé]`.
- Les gestes demandés sont tous là et répondent : trois panneaux avec languettes, séparateur déplaçable au clavier (flèches), raccourcis, un clic sur un en-tête déplie, recherche ⌘K.

## 2. Écarts au design system à corriger dans la maquette

Classés par effet sur la cohérence du produit. Chaque ligne donne l'endroit, le constat et la correction proposée.

### 2.1 Le bouton principal n'est pas celui du design system

- `[observé]` « Valider », « Publier », « Nouvelle conversation », « Lier » sont en `navy` plein avec texte blanc (`.btn.primary`) ; « Délier » est en rouge plein (`.btn.danger`) ; le bouton d'envoi est le seul en `sun`.
- `[document]` Le bouton principal est `sun` + `ink`, un seul par vue (Button) ; `design` réserve ce bouton au geste neuf : relire puis « OK » (cp17, cp26) ; `red` ne porte que `blocked`.
- Effet : dans le panneau de conversation, deux éléments forts se font concurrence (envoi jaune, « Valider » bleu) ; le geste qui rend le produit moderne n'a pas la couleur de la marque.
- Correction `[hypothèse]` : « Valider » (barre des changements et pied de la relecture) et « Publier » prennent `.af-btn--primary` ; le bouton d'envoi devient neutre (`ink` sur `surface`, `sun` seulement pendant « Interrompre » n'est pas nécessaire non plus : `ink` plein convient) ; « Nouvelle conversation », « Lier », « Délier » deviennent des `.af-btn` secondaires, « Délier » gardant sa confirmation.

### 2.2 Couleurs hors palette et valeurs écrites en dur

- `[observé]` La feuille de style n'importe pas le fichier de tokens du design system : elle redéclare onze couleurs et en ajoute douze qui n'existent pas : `--chart-1` à `--chart-4` (rampe verte ad hoc), `--git-add`/`--git-del` et leurs fonds (`#2f6f26`, `#e6f4e2`, `#af282c`, `#fbeaea`), `--surface-soft` et `--line-soft` (mélanges en transparence), `#9a5b00` (nombres du code, marque « M » de l'arbre, avertissement repository), `#f4e1e1`/`#af282c` écrits en littéral pour « Bloqué », `#fff` pour le texte sur `navy`, `rgba(75,60,60,.25)` pour le voile mobile.
- `[document]` Le design system a déjà ce qu'il faut : `photon-tint`/`photon-strong` (4,7:1), `red-tint`/`red` (5,3:1), `orange-strong` (5,3:1), `chart-context`/`chart-highlight`/`chart-band`, `hairline`/`stroke`/`focus`. `design#d8` et `design#d10` : aucune valeur hors du fichier de tokens.
- Correction : repartir de `tokens.css` du design system, puis mapper : `git-add-bg → photon-tint`, `git-add → photon-strong`, `git-del-bg → red-tint`, `git-del → red`, `#9a5b00 → orange-strong`, « Bloqué » → `red-tint`/`red`. `surface-soft` et `line-soft` sont une nuance que le design system n'a pas : soit les retirer (prendre `surface` et `line`), soit les proposer au design system (§ 4). Les quatre verts des graphiques : voir § 4.3.

### 2.3 Ombres portées

- `[observé]` Quatre ombres portées (`0 8px 24px`) sur les menus (conversation, espace, maquette) et la liste de mention ; une ombre sous l'en-tête collant d'un fichier relu ; des contours simulés en `box-shadow: inset` sur la ligne courante, l'onglet actif et les cartes sélectionnées ; un anneau `0 0 0 2px navy` sur la carte d'agent ciblée.
- `[document]` « Borders, not shadows » (Principles) ; `design` : aucune ombre, aucun halo ; `design#q15` demande que l'ombre éventuelle des menus soit tranchée avec le design system.
- Correction : menus et liste de mention sur `background` avec bordure `hairline` `line-strong` et `radius-md`, sans ombre ; les contours `inset` deviennent de vraies bordures `line` ; l'en-tête collant se sépare par un filet `line`. Si le product owner tient à une élévation pour les menus, l'enregistrer comme exception datée dans `design` (voir § 4.1).

### 2.4 Le jaune porte des états

- `[observé]` `sun-tint` sert à « à publier » (pastille, drapeau et point `sun` dans la navigation), à la ligne d'historique choisie, à la barre « Connexion au serveur perdue » et aux conditions de passage d'un statut (`.gk.cf`) ; soit quatre usages concurrents dans une même vue possible.
- `[document]` « Status never uses yellow » ; `sun-tint` est le surligneur : une seule chose mise en valeur par vue ; `design` : un statut n'est jamais jaune.
- Correction `[hypothèse]` : garder `sun-tint` pour une seule chose, l'état qui attend l'utilisateur (« à publier » et « à relire », avec le mot) ; la connexion perdue passe en `orange-tint` + `orange-strong` (« À risque » est le sens du design system) ou simplement `surface` + icône ; la version choisie de l'historique prend un contour `ink` `hairline` comme cp14 ; les conditions de passage prennent `surface`.

### 2.5 Statuts : marques et contrastes

- `[observé]` Le point de statut `retired` est en `line` (#e3dfd5, invisible sur `surface`), `done` en `ink-muted` ; la pastille « Bloqué » est en littéral ; six familles de points n'ont que la couleur et un `title`.
- `[document]` `status-done` est `ink` avec ✓ ; « Always with the word or icon » ; `design` : jamais une information par la seule couleur, et `retired` a un point `line-strong`.
- Correction : `done` → `ink` ✓, `retired` → `line-strong`, « Bloqué » → tokens ; dans la navigation le point reste un rappel, le mot est porté par la pastille de la page : acceptable, à condition que le nom accessible dise « Statut : … » (déjà fait `[observé]`).

### 2.6 Typographie sous le plancher du système

- `[observé]` 25 règles en 11 px et 2 en 10 px (clés `.rk` et comptes `.cnt` de la navigation, `kbd`, étiquettes `[déclaré]`, « bientôt », marques A/M de l'arbre, libellés du graphe et de la carte des types) ; 52 règles en 12 px et 51 en 13 px ; le titre d'accueil est en 40 px/600, taille qui n'existe pas dans l'échelle (`h1` 32/600, `display` 48/700).
- `[document]` Le plus petit style est `label` (12 px mono) ; `small` est 14 px ; « Use the named styles; no literal px ».
- Correction : plancher à 12 px pour tout texte mono, 13 px toléré pour le texte secondaire d'un composant dense (à enregistrer, § 4.4), 14 px ailleurs ; l'accueil prend `display` (48/700) ou `h1` (32/600) ; dans le code Angular, les tailles viennent des styles nommés (`--text-label`, `--text-small`…), pas de la maquette.

### 2.7 Espacements et rayons hors échelle

- `[observé]` 343 remplissages, marges ou écarts en pixels littéraux contre 56 en tokens ; valeurs fréquentes 6, 10, 12, 14, 18, 22, 28 px ; rayons 12 px (zone de saisie, barre des changements) au-dessus de `radius-md` (8 px, « the largest radius in the system »), et 2/3 px pour les pastilles de couleur et `kbd`.
- Correction : la maquette peut rester approximative, mais le code du front doit retomber sur 4/8/16/32/64 (`design#d8`) ; la zone de saisie et la barre des changements prennent `radius-md` ; pastilles et `kbd` prennent `radius-sm` ou `radius-none`.

### 2.8 Mouvement

- `[observé]` Transitions de 280 ms ; une roue (`.spin`, `.tstat.run`) tourne en continu pendant un outil en cours et, en mouvement réduit, tourne encore mais en 3 s.
- `[document]` `design#q23` propose 150 ms (survol, focus) et 200 ms au plus (arrivée d'un panneau), et une préférence de mouvement réduit qui coupe tout.
- Correction : 200 ms pour les panneaux, 150 ms pour le reste ; en mouvement réduit la roue devient un point fixe `navy` ; le photon ne bouge jamais (tenu `[observé]`).

### 2.9 Mots et marque

- `[observé]` Libellés « FRONT MATTER », « Repositories », « Copier » ; la marque est un seul disque photon sans lockup ; les agents du design system sont recolorés par rôle (variante D).
- `[document]` `experience` évite « frontmatter » (« Les propriétés de cet artefact ») ; le lockup est « Agentic Factory » suivi du photon ; « No other colour enters an illustration ».
- Correction : « FRONT MATTER » → « Propriétés de l'artefact » ou « En-tête » ; « Repositories liés » reste le mot du vault (`experience#q29` ouvert). Le photon seul comme marque d'application est une bonne signature `[hypothèse]`, à écrire dans `design#q17` avec la place du lockup complet (connexion, « À propos »). Les agents colorés : décision du product owner, à enregistrer dans le design system (§ 4.2) ; noter que le Product Manager en `sun` met un second champ jaune dans toute vue qui a déjà le bouton principal.

## 3. Expérience d'usage : ce qui gêne encore

Par ordre d'importance pour un product owner qui travaille toute la journée dans l'outil.

1. **Les onglets débordent sans le dire** `[observé]` : à cinq onglets dans un panneau de lecture de 700 px, le dernier n'est plus visible et aucun indice (ombre, flèche, menu) ne le signale ; on a vu « Repositories liés » affiché alors que le dernier onglet visible était « Équipe des agents ». cp32 prévoit un menu « Tous les onglets » : à ajouter, avec un dégradé ou un chevron de débordement.
2. **« Valider » est offert avant toute relecture** : la barre « 2 changements · Relire · Valider » permet de committer sans avoir ouvert le diff. Le produit se définit par « relire puis OK ». Proposition `[hypothèse]` : « Relire » est l'action principale de la barre tant que la relecture n'a pas été ouverte, « Valider » devient principale (et `sun`) dans le pied de la relecture ; la barre garde « Valider » en secondaire pour les habitués.
3. **Les menus ne se ferment pas à Échap** et n'ont ni navigation au clavier (flèches) ni `aria-expanded` sur leur bouton (sauf le titre de conversation) `[observé]` ; la liste de mention gère Échap, les autres non. À aligner sur un seul composant menu (§ 4.1).
4. **La bande d'activité n'existe qu'à la souris** : les chiffres par jour sont dans une infobulle au survol, inaccessibles au clavier et au lecteur d'écran au-delà du total `[observé]`. Proposition : un `title` ou `aria-label` par jour, et le total du jour courant écrit sous la bande.
5. **Un élément mort sur le premier écran** : la suggestion « Ajuster la roadmap · bientôt » est un bouton qui ne fait rien tant que le type n'existe pas. Mieux vaut deux suggestions vivantes que trois dont une morte `[hypothèse]`.
6. **Les messages de l'utilisateur sont des bulles à droite** `[observé]` ; `design` cp19 et `design#q20` écartent la bulle de messagerie comme « vu partout ». Si le product owner veut l'affichage habituel d'un agent, la bulle peut rester, mais en pleine largeur à gauche, sur `surface`, avec « Vous » en `small`, ce qui garde la lecture en colonne et évite le va-et-vient du regard.
7. **Le rail replié est une barre d'icônes sans libellé** `[observé]`, ce que la table « À éviter » de `design` nomme ; les `title` existent. À garder si le product owner le veut, mais avec un libellé au focus ou en le réservant aux très petites largeurs.
8. **L'arbre de la relecture montre les slugs des dossiers** (`ftr-011-se-reperer-et-reprendre-le-travail-dans-un-espace-a`) alors que la navigation montre des titres et des ID `[observé]` ; une même chose avec deux styles est un défaut (`design#d8`). Proposition : ID + titre, le chemin en `title`.
9. **L'espace introuvable n'a pas de sortie** : la phrase est juste, mais rien ne propose « Réessayer » ni le choix d'un autre espace (cp8 : une phrase et une sortie), et le panneau de conversation reste ouvert et actif à côté `[observé]`.
10. **Aperçu au survol des ID** : il n'apparaît qu'à la souris ; au focus clavier il devrait aussi s'afficher. Dans le fil de conversation il n'apparaît pas du tout (`data-prev` absent).
11. **Raccourcis** : ⌘J ouvre les téléchargements dans Chrome et ⌘\ varie selon les claviers ; prévoir une alternative visible (les languettes y pourvoient) et documenter les raccourcis dans le menu de l'espace.
12. **Le mobile reste codé** (barre basse, tiroir, voile) alors que le product owner l'exclut ; le retirer réduit les états à maintenir et évite que `design` et `experience` gardent des règles à 700 px sans objet.
13. **Chargement de tiers** : `highlight.js` et `mermaid` viennent de CDN ; le front doit les embarquer comme les polices (`design#d11`, sécurité des contenus) ; `vault-docs.js` de 2,2 Mo est un artefact de maquette, le front lira l'API.

## 4. Ce que le design system devrait gagner

Le design system Agentic Factory décrit des présentations et un site de feuille de route ; agf-studio est la première application. La maquette montre ce qui manque. Proposition : une section « Screen components » dans le design system, avec les décisions ci-dessous, chacune datée et révisable comme `design#d1`/`design#d3` (`design#q25`).

### 4.1 Composants d'application à définir

| Composant | Proposition de tokens `[hypothèse]` |
|---|---|
| Champ et zone de saisie | hauteur `control-h` 36 px, bordure `hairline` `line-strong`, focus `focus` `navy`, `radius-sm` ; la zone de saisie composée (pièces jointes, envoi) prend `radius-md` au plus |
| Menu, liste de choix, mention | `background`, bordure `hairline` `line-strong`, `radius-md`, remplissage `space-xs`, élément `space-sm` × `space-md`, survol `surface`, sans ombre ; Échap ferme, flèches naviguent, `aria-expanded` sur le déclencheur |
| Infobulle | `ink` sur `background` inversé est hors palette : préférer `background` + bordure `line-strong` + texte `ink`, 12 px mono pour les chiffres |
| Onglets de panneau | hauteur 48 px, séparateurs `line`, actif souligné `navy` 2 px, débordement en menu « Tous les onglets » |
| Onglets de page (sous-onglets) | même règle, compte en `label` `ink-muted` |
| Barre d'état brève (connexion, publié) | `surface` + icône `ink-muted` par défaut, `orange-tint` + `orange-strong` pour une dégradation, `photon-tint` + `photon-strong` pour un succès ; jamais `sun-tint` |
| Bloc d'erreur d'agent | `red-tint`, filet gauche `red` de `stroke`, titre `body-strong`, sortie en lien `navy` : la maquette l'a, il suffit de l'écrire |
| Bouton icône | 32 px, `radius-sm`, `ink-muted` → `ink` au survol sur `surface` |
| Squelette de chargement | cp29 existe dans `design` ; à remonter dans le design system |
| Arbre et ligne de navigation | hauteur 30 px, indentation `space-md`, ligne courante `background` + bordure `line`, point de statut 8 px |

### 4.2 Couleurs de rôle des agents

Décision du product owner du 2026-10-31 : chaque agent porte une couleur (Supervisor `photon`, Product Manager `sun`, Business Analyst `navy`, UX Designer `pink`, Architect `cyan`, Developer `orange`), l'œil et les accessoires inchangés. Le design system dit l'inverse (« No other colour enters an illustration ») : à écrire comme règle « Agents of the method » avec la table de correspondance, les fichiers SVG dérivés et deux garde-fous : l'œil reste le seul `photon` pur, et un agent `sun` ne paraît jamais dans la même vue qu'un bouton principal `sun` au-dessus de la taille d'une mention (sinon le Product Manager prend `green` `#10833b`, secondaire Bpifrance non employé ailleurs) `[hypothèse]`.

### 4.3 Couleurs des graphiques verts

Le product owner veut des graphiques verts ; le design system interdit `photon` et `sun` comme barres (sous 3:1 sur blanc) et donne `chart-context` taupe + `chart-highlight` + une seule pastille `photon`. Mesures sur la maquette `[observé]` : `#e4f5e0` 1,1:1, `#b6e3ab` 1,4:1, `#69cd59` 2,0:1, `#3f8f33` 4,1:1 sur blanc.
Deux voies `[hypothèse]` :
- rester dans la règle : barres en `chart-context`, la période courante en `chart-highlight`, le jour d'aujourd'hui marqué par la pastille `photon`, le chiffre en `kpi-value` ; c'est ce que « numbers first » demande, et les tuiles restent calmes ;
- ou ajouter au design system une rampe `photon-1…4` officielle (la maquette en a une plausible), réservée aux marques (jamais au texte), avec un contour `hairline` `line` pour que les pas clairs restent lisibles, et une note disant qu'elle est l'exception d'agf-studio à « photon = une seule chose par vue ».
La seconde voie est celle que le product owner a validée ; elle demande d'écrire l'exception.

### 4.4 Échelle typographique et tailles d'écran

Ajouter `small-mono` (12 px/1,3, 500, mono, pour clés et comptes) et une taille de corps dense 15 px/1,5 pour les panneaux (conversation, Méthode) ; interdire tout texte sous 12 px ; déclarer `control-h` 36, `icon-btn` 32, `row-h` 30, `pane-head-h` 48, `side-w` 272 (220–420), `strip-w` 40 comme tokens de layout d'application, à côté des tokens de slides.

### 4.5 Diff et code

Enregistrer les couleurs de relecture décidées le 2026-10-31 avec les tokens existants : ajout `photon-tint` + marge `photon-strong` + `+`, retrait `red-tint` + marge `red` + `−`, en remplacement de `design#d18` (navy-tint et texte barré) pour sc-014 ; l'historique sc-006 suit la même règle pour n'avoir qu'un composant de diff. Palette de coloration syntaxique à partir des tokens : mots-clés `navy`, chaînes `photon-strong`, nombres `orange-strong`, commentaires `ink-muted` ; c'est ce que fait la maquette, à l'exception des nombres en `#9a5b00`.

### 4.6 Mouvement et marque d'application

Fixer `motion-fast` 150 ms et `motion-panel` 200 ms avec la courbe de la maquette, et « mouvement réduit = aucune animation » (réponse à `design#q23`). Pour `design#q17` : la marque d'application est le disque photon seul dans la navigation, le lockup complet « Agentic Factory ● » et le logo Bpifrance paraissent sur l'écran de connexion et dans « À propos » de l'espace.

## 5. Décisions à prendre par le product owner

1. Bouton principal : `sun` pour « Valider »/« Publier » et envoi neutre (règle du design system), ou garder `navy` et l'écrire comme exception.
2. `sun-tint` : réservé à « à relire / à publier », ou à l'artefact lu (`design` cp3) ; pas aux deux.
3. Messages de l'utilisateur : bulle à droite (maquette) ou bloc pleine largeur à gauche (`design` cp19).
4. Graphiques verts : règle du design system (taupe + une pastille photon) ou rampe `photon` ajoutée au design system.
5. Agents colorés : confirmer la table de § 4.2 et le cas du Product Manager jaune.
6. Largeur de lecture : 92 caractères (maquette) ou toute la largeur (`design` cp9, `design#d19`) ; question déjà ouverte le 2026-10-31.
7. Statuts traduits (« Brouillon », « Actif ») ou valeurs de la méthode (`design#d5`).
8. Menus : sans ombre (règle) ou ombre enregistrée comme exception.

## 6. Corrections apportées à la maquette le 2026-10-31

À la demande du product owner (« Yes, fix the mock-up »), la maquette `index.html` a été corrigée le jour même ; la version d'avant est conservée hors du vault. Chaque écran a été revérifié dans le navigateur à 1440 px, sans erreur de console. Les choix faits sont la règle du design system quand elle est nette, et la proposition `[hypothèse]` de cette note ailleurs ; les décisions du § 5 restent ouvertes, la maquette montre simplement la lecture « règle du design system » de chacune, sauf celles que le product owner avait déjà tranchées (agents colorés, diff aux couleurs de git, graphiques verts, largeur 92 caractères, statuts traduits, bulles).

- **Tokens** (§ 2.2) : le bloc `:root` reprend tous les tokens de `src-005` avec leurs valeurs, plus une section « ajouts d'agf-studio » nommée comme telle : rampe `chart-1…4` (marques seulement), `diff-add`/`diff-del` et leurs fonds mappés sur `photon-tint`/`photon-strong`/`red-tint`/`red`, `surface-soft`/`line-soft`, tailles d'application (`control-h`, `icon-btn`, `row-h`, `pane-head-h`, `strip-w`, `rail-w`). Plus aucune couleur littérale dans la feuille de style hors de ce bloc : « Bloqué », les nœuds, les barres, la coloration syntaxique et le voile mobile lisent les tokens ; `#9a5b00` est devenu `orange-strong`.
- **Bouton principal** (§ 2.1) : `.btn.primary` est `sun` + `ink` ; « Valider » et « Publier » le portent ; « Nouvelle conversation », « Lier » et « Délier » sont des boutons secondaires, « Délier » en texte `red` avec sa confirmation ; le bouton d'envoi est `ink` sur `background`, « Interrompre » un contour `line-strong`.
- **Un seul bouton principal par vue et relecture d'abord** (§ 3.2) : dans la barre des changements, « Relire » est principal et la ligne dit « n changements · non relus » tant que la relecture n'a pas été ouverte ; une fois ouverte, « Valider » devient principal dans la barre, sauf quand l'onglet de relecture est affiché, où c'est son pied qui porte le bouton `sun` ; un changement arrivé après la relecture la rend à nouveau nécessaire.
- **Ombres** (§ 2.3) : plus aucune ombre portée ; menus et liste de mention tiennent par leur bordure `line-strong` ; l'en-tête collant d'un fichier relu se sépare par un filet ; la carte d'agent ciblée prend l'anneau `focus`. Les anneaux `inset` de 1 px des lignes courantes restent, ce sont des filets.
- **Jaune** (§ 2.4) : `sun-tint` ne marque plus que « à relire / à publier » ; la connexion perdue est en `orange-tint` + `orange-strong`, la version choisie de l'historique a un contour `ink`, les conditions de passage un contour `line-strong` ; le point « à publier » n'est plus un disque `sun` plein.
- **Statuts** (§ 2.5) : `done` en `ink`, `retired` en `line-strong`, partout (points, badges, graphe, cycles de vie, barres empilées).
- **Typographie** (§ 2.6) : plus aucun texte sous 12 px (27 règles relevées) ; le titre d'accueil est le style `display` (48 px, 700).
- **Rayons et données** (§ 2.7) : 8 px au plus (zone de saisie, barre des changements) ; pastilles de couleur et légende à angle droit ; barres et bande d'activité sans arrondi (« bars square »).
- **Mouvement** (§ 2.8) : 200 ms pour les panneaux, 150 ms pour les survols ; en mouvement réduit, les roues deviennent un point fixe.
- **Mots** (§ 2.9) : « Front matter » est devenu « En-tête » dans la page et dans la relecture.
- **Onglets** (§ 3.1) : un bouton « Tous les onglets » liste les onglets ouverts (titre, clé, onglet courant, « Fermer les autres onglets »), l'onglet actif est ramené dans la barre, un dégradé signale le débordement à droite.
- **Menus** (§ 3.3) : Échap ferme tout menu et rend le focus à son déclencheur ; `aria-expanded` est tenu sur les déclencheurs des menus de l'espace, des états et des onglets.
- **Activité** (§ 3.4) : chaque jour de la bande est focalisable, porte un `aria-label` et un `title` avec ses chiffres, et l'infobulle s'affiche aussi au focus.
- **Relecture** (§ 3.8) : l'arbre nomme les dossiers d'artefacts par leur ID et leur titre, le chemin reste en infobulle.
- **Espace introuvable** (§ 3.9) : la phrase est suivie d'une aide et de deux sorties, « Réessayer » et « Choisir un autre espace ».
- **Aperçu des ID** (§ 3.10) : il s'affiche aussi au focus clavier.

Non touché, car à décider ou hors de la maquette : les bulles des messages de l'utilisateur (§ 3.6), la suggestion « bientôt » (§ 3.5), le rail d'icônes (§ 3.7), le mobile (§ 3.12), les tiers chargés depuis un CDN (§ 3.13), les espacements littéraux (§ 2.7, affaire du code Angular), la rampe verte des graphiques (§ 4.3) et la couleur `sun` du Product Manager (§ 4.2).

## 7. Pistes

- Des décisions `design` (bouton principal, `sun-tint`, diff, mouvement, marque) et une extension du design system Agentic Factory (§ 4), à déposer au même endroit que `src-005`.
- Le fichier `tokens.css` du front (`design#d10`) est le bon endroit pour fixer tout cela avant toute feature d'interface ; le bloc `:root` corrigé de la maquette en est un brouillon utilisable.
- Les points § 2.6 et § 2.7 (styles nommés, échelle d'espacement) se règlent dans le code Angular, qui lit les tokens, plutôt que dans la maquette.
