---
id: src-013
type: source
title: "Revue de la maquette face au design system"
status: active
template_version: 1
origin: document
dated: 2026-10-31
from: "inbox/revue-maquette-design-system-2026-10-31.md"
sha256: "c874afea2131173f0e1f94357e30fbaca7f67c883a3e16cd91096c34386105b1"
author: "à préciser"
replaces: null
---

# src-013 · Revue de la maquette face au design system

## Résumé

### Qui

Le product owner d'agf-studio, équipe Agentic Factory, demande la revue et arbitre plusieurs essais. L'auteur de la note n'est pas explicitement identifié par son rôle.

### Ce que dit le document

- La revue compare la maquette au design system Agentic Factory, sur navigateur de bureau à 1440 × 900 ; elle distingue observations, références documentaires et propositions (introduction, sections 1 et 2) [document].
- Les écarts portent sur l'accent du bouton principal, les couleurs et espacements hors tokens, les ombres, les statuts, la typographie, le mouvement et les libellés ; la section 6 décrit les corrections effectuées dans la maquette et les choix laissés ouverts (sections 2 à 6) [document].
- Le second passage décrit un rendu additif de la conversation, la conservation des brouillons, le défilement conditionnel, le repli des actions, le focus et les raccourcis ; il sépare les propositions des modifications effectivement faites dans la maquette (sections 8.1 à 8.6) [document].
- L'accueil centré sur les reprises du produit et l'aplat jaune d'accueil ont été essayés puis retirés à la demande du product owner ; l'accueil final reste centré sur la conversation (sections 8.7, 8.8 et 8.11) [document].
- Les essais de navigation regroupent les actions en tête, puis Connaissance, Livraison et Conversations, avec recherche modale, filtres et pages d'outil sans onglet. La note conserve les décisions encore à formaliser dans le vault (sections 8.9 et 8.11) [document].
- La direction retenue pour les agents conserve les illustrations existantes avec couleurs dérivées des rôles, saturation réduite de 30 %, cadre commun centré sur la capsule et mentions en kebab-case ; plusieurs choix de couleur restent ouverts dans la note (section 8.10) [document].
- La dernière passe fixe une échelle de styles et des rôles de couleur, puis décrit les corrections appliquées à la maquette ; elle ne clôt pas les questions d'accent, de densité ou de couleurs des agents (section 9) [document].

### Pistes

- Employer cette source pour retracer les arbitrages de design, en conservant la différence entre essai de maquette, choix produit formalisé et preuve du code [hypothèse].
- Lire les décisions actuelles du vault avant de reprendre une question ou une proposition datée : certaines ont pu être tranchées depuis le document [hypothèse].

### Questions ouvertes

- Quel rôle a rédigé cette note ? Le document ne le précise pas.
- Les points de design encore ouverts au 31 octobre sont-ils tous couverts par les décisions actuelles du produit ?

## Texte promu

```text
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

## 8. Fluidité et signature (second passage, 2026-10-31)

Second passage sur la maquette avec une seule question : qu'est-ce qui rend l'usage fluide, et qu'est-ce qui distingue agf-studio d'une application d'IA générique (accueil vide avec champ de saisie, bulles, avatar, liste d'outils, texte qui s'écrit mot à mot). Constats sur la maquette servie en local, code à l'appui.

### 8.1 Ce qui freine la fluidité

- **8.1.1 Le fil est reconstruit en entier toutes les 45 ms pendant la réponse.** `renderThread()` réécrit `innerHTML` du fil à chaque tic du flux et force `scrollTop = scrollHeight`. Conséquences : impossible de remonter lire pendant que l'agent écrit (la vue est ramenée en bas), la sélection de texte est perdue, les `details` ouverts se referment, les liens survolés perdent leur état. C'est le premier frein ; si le front Angular reproduit le motif, il le reproduira à l'échelle. Correction : rendu additif (on ajoute et on met à jour le dernier bloc seulement), ancrage de défilement conditionnel (coller en bas seulement si l'utilisateur est à moins de 80 px du bas, sinon une pastille « Nouveau message ↓ » en bas du fil), et `overflow-anchor` du navigateur pour le reste.
- **8.1.2 Le texte s'écrit mot à mot.** Quatre mots par tic, 45 ms : c'est l'effet machine à écrire de tous les assistants, plus lent que le flux réel, et il fait sauter la mise en page à chaque ligne. Proposition : faire paraître le texte par bloc (paragraphe, liste, ligne d'outil) avec un seul fondu d'opacité de `dur-fast`, sans curseur clignotant. Le photon ne s'anime jamais (règle du design system) : aucun indicateur pulsant.
- **8.1.3 La trace d'outils reste dépliée après le tour.** Sept lignes Read/Grep/Edit par tour, toutes conservées : le fil s'allonge, le défilement devient lourd et la réponse se noie. La trace est pourtant la preuve d'honnêteté du produit. Proposition : pendant le tour, la trace est visible ; une fois le tour fini, elle se replie en une ligne « 7 actions · 3 s · 2 fichiers modifiés » dépliable, et seules les lignes Edit restent visibles sous la réponse. `details` natif, pas d'animation de hauteur.
- **8.1.4 Les apparitions sont sèches.** La barre « 2 changements » apparaît et disparaît sans transition, l'ouverture d'un onglet et le passage accueil → conversation remplacent le contenu d'un coup, seul le panneau a une translation de 24 px. Proposition : une seule grammaire de mouvement, déjà dans les tokens (`dur`, `dur-fast`, `ease`) : translation de 8 px + opacité pour ce qui apparaît, `document.startViewTransition` pour le changement d'onglet et l'accueil → conversation (même document, dégradation sans effet si l'API manque), hauteur animée de la barre de changements. Rien d'autre ne bouge.
- **8.1.5 Le brouillon n'est pas conservé.** `store` garde la largeur des panneaux et l'état du menu latéral, pas le texte saisi : changer de conversation ou d'onglet perd le message en cours. Conserver le brouillon par conversation (localStorage dans la maquette, serveur dans le front, cf. sty-078).
- **8.1.6 Le clavier s'arrête à trois raccourcis.** ⌘K recherche, ⌘B menu latéral, ⌘J conversation. Il manque : `⌘⏎` Valider depuis la relecture, `⌘⇧⏎` Publier, `/` ou `⌘L` pour aller au champ de saisie depuis n'importe où, `⌘1…9` pour les onglets, `⌘W` fermer l'onglet, `⌘[`/`⌘]` onglet précédent/suivant, `Échap` pour interrompre le tour quand le champ a le focus. Les afficher dans l'infobulle de chaque commande (mono, 12 px) et dans une feuille `?`. La fluidité des utilisateurs réguliers passe par là, pas par l'animation.
- **8.1.7 Les focus sont posés par minuterie.** `setTimeout(..., 300)` après chaque changement de vue : fragile si `dur` change ou vaut 0 (mouvement réduit). Poser le focus sur `transitionend` ou immédiatement quand `dur` est 0.
- **8.1.8 Le premier retour est un spinner et « Réflexion… ».** Entre l'envoi et la première ligne d'outil, l'utilisateur ne voit qu'une roue. Proposition : afficher dès l'envoi la ligne d'événement « Branche `feat/…` » si elle est créée, puis la première action dès qu'elle est connue ; le spinner ne reste que sur la ligne en cours. Le temps perçu baisse sans accélérer rien.

### 8.2 Ce qui fait ressembler la maquette aux assistants génériques

- Accueil centré sur une salutation et un grand champ de saisie, avec des pastilles de suggestion.
- Message utilisateur en bulle grise alignée à droite ; réponse sous un en-tête avatar + nom.
- Liste d'outils en lignes mono sous l'en-tête, texte mot à mot, roue « Réflexion… ».
- Un bouton d'envoi rond en bas à droite du champ, un trombone à gauche.

Aucun de ces éléments n'est faux ; ensemble ils font « encore un chat ». Le produit n'est pas un chat : c'est un vault d'artefacts versionné, construit par une méthode, avec des décisions tracées. Tout ce qui montre cela différencie.

### 8.3 Ce qui distingue déjà, à amplifier

- **8.3.1 Le diff de sens.** La relecture montre « Statut draft → ready », « Raison : [document] … » et non des lignes de fichier : c'est unique et c'est le cœur du produit. L'amplifier : en tête de chaque changement, une phrase en langage produit (« ftr-011 passe de brouillon à prêt ; sty-055 reçoit la décision d2 »), puis le diff d'en-tête, puis le diff de lignes replié. Même phrase dans la barre « 2 changements » et dans le message de commit proposé.
- **8.3.2 Les marques de provenance.** `[déclaré]`, `[document]`, `[hypothèse]` en étiquettes mono existent dans les artefacts. Les porter dans les réponses de l'agent : quand il affirme, l'étiquette suit ; quand il suppose, `hypothèse` est visible. Aucun assistant ne fait cela ; c'est la méthode rendue visible.
- **8.3.3 La méthode comme fil conducteur.** « Skill agf-feature · checklist de passage à ready » est aujourd'hui une ligne d'outil parmi d'autres. En faire une étape : « Passage à ready · 3 critères vérifiés sur 3 », dépliable sur les critères. L'utilisateur voit un processus auditable, pas une improvisation.
- **8.3.4 Les voix du super agent et les illustrations.** « voix Product Manager » avec l'illustration en 16 px est un signe discret ; le rendre lisible : illustration en 24 px au premier tour d'une voix, nom de la voix en étiquette mono. Les couleurs de rôle restent la décision 5.5.
- **8.3.5 Les nombres d'abord.** La bande d'activité, les trois indicateurs mono 40 px, les compteurs dans le menu latéral : c'est le design system et c'est rare dans un assistant. Garder le mono pour tout identifiant et tout nombre dans les réponses aussi (`ftr-011`, `+35 −5`, `3 s`).
- **8.3.6 Le surligneur.** `sun-tint` est « le surligneur » du design system. Lui donner le seul mouvement signature du produit : quand un changement est validé, la ligne de l'artefact dans le menu latéral et son onglet reçoivent un fond `sun-tint` qui s'estompe en `dur` × 4 (≈ 800 ms) ; pareil pour le passage lu dans un artefact ouvert depuis une citation. Un seul geste, reconnaissable, qui ne touche ni le photon ni une couleur de statut.

### 8.4 Propositions qui changent la silhouette (décisions PO)

- **8.4.1 Un accueil qui part du produit, pas d'une page blanche.** Remplacer « Quelle est la suite, Lucas ? » + champ par « Où en est le produit » : en premier les reprises (« 2 changements attendent votre relecture », « q12 bloque ftr-011 », « 3 features prêtes sans conversation »), chacune cliquable et menant à l'endroit exact ; ensuite l'activité et les indicateurs ; le champ de saisie reste présent, en second plan, avec la même largeur que dans une conversation. Les pastilles de suggestion deviennent ces reprises, calculées, et non des exemples. C'est le levier de différenciation le plus fort et le plus visible.
- **8.4.2 Le message utilisateur sans bulle.** Bloc aligné à gauche comme la réponse, filet gauche `ink` de `stroke`, initiales en étiquette mono (« LD ») ; l'agent garde le photon et sa voix. Le fil devient un journal de travail à deux voix, pas une messagerie. Décision 5.3 de la § 5, reformulée.
- **8.4.3 Le champ de saisie comme ligne de commande.** Pas de bouton rond : « Envoyer ⏎ » en texte à droite quand il y a du contenu, « Interrompre Échap » pendant un tour, mentions `@` et citations d'artefacts `ftr-011` complétées en ligne (existe déjà en partie). L'envoi en `sun` n'est pas nécessaire : le bouton principal de la vue reste Valider / Publier.
- **8.4.4 Le titre de la conversation est l'intention, pas le sujet.** « Passer ftr-011 à ready » est déjà une intention : s'y tenir partout (onglet, menu, commit). Quand l'intention est atteinte, le marquer dans l'en-tête (état « atteinte · commit a41f0c2 ») au lieu d'une liste d'onglets neutres.

### 8.5 Ordre proposé

1. 8.1.1, 8.1.2, 8.1.3, 8.1.4, 8.1.5, 8.1.7, 8.1.8 : corrections de fluidité sans décision, applicables à la maquette dès maintenant et à reporter dans le front.
2. 8.1.6 et 8.3.6 : clavier complet et surligneur signature, sans décision non plus.
3. 8.3.1 à 8.3.5 : amplification de ce qui distingue, sans écart au design system.
4. 8.4.1 à 8.4.4 : silhouette, à trancher par le product owner avec la § 5.

### 8.6 Corrections appliquées à la maquette le 2026-10-31 (second passage)

Appliquées dans `maquette/index.html`, vérifiées dans le navigateur sans erreur de console. Copie avant correction conservée hors du vault.

- **8.1.1** Le fil n'est plus reconstruit pendant le tour : `renderLive()` ajoute un bloc ou met à jour le dernier ; `renderThread()` ne sert plus qu'au chargement et à la fin du tour. Ancrage de défilement : le fil ne colle en bas que si le lecteur y est déjà (moins de 80 px) ; sinon une pastille « Nouveau message ↓ » (`#new-pill`, `position: sticky`) ramène en bas. Envoyer un message ou ouvrir une conversation recolle en bas.
- **8.1.2** Plus de mot à mot : le texte paraît par paragraphe (cadence 160 ms + 14 ms par mot, plafond 900 ms), la réflexion paraît entière avec sa roue, chaque bloc entre par `blk-in` (4 px + opacité, `dur-fast`). `dur-fast` passe à 0 en mouvement réduit.
- **8.1.3** Après le tour, les actions se replient en `details.trace` : « 8 actions · 3 s · 2 fichiers modifiés » ; les lignes Edit/Write restent visibles sous le résumé, le texte reste en place. Un tour en cours reste à plat.
- **8.1.4** La barre de changements prend et rend sa hauteur en `dur` (`grid-template-rows` 0fr/1fr, `setChanges()`). Le changement d'onglet du lecteur passe par `document.startViewTransition` limité à `#doc` (`view-transition-name: doc`, racine sans animation), seulement quand le lecteur est visible et que `dur` n'est pas nul ; l'onglet actif défile en douceur.
- **8.1.5** Brouillon conservé par conversation (`DRAFTS` dans localStorage) et pour l'accueil ; effacé à l'envoi ; restauré par `renderComposer()` sans écraser une saisie en cours.
- **8.1.6** Raccourcis ajoutés : `⌘⏎` action principale (Relire, puis Valider, puis Publier), `⌘⇧⏎` Publier, `Échap` interrompt le tour, `/` va au champ de saisie, `?` ouvre la feuille des raccourcis (`<dialog>` natif), `⌘⇧←/→` onglet précédent/suivant, `⌘⌫` ferme l'onglet courant, `⌘J` ouvre et focalise la conversation. Infobulles des boutons Relire, Valider, Publier avec leur raccourci ; bouton « ? raccourcis » dans le champ de l'accueil. `⌘1…9` et `⌘W` sont écartés : le navigateur les garde. Entrée seule envoie ; `⌘⏎` n'envoie plus.
- **8.1.7** `focusAfter()` pose le focus à `transitionend` du panneau (repli à `dur` + 80 ms, immédiat quand `dur` vaut 0) ; les minuteries de 300 ms sont retirées.
- **8.1.8** Au premier message d'une conversation, l'événement « Branche `feat/…` créée pour cette conversation » paraît aussitôt ; le premier bloc de l'agent arrive à 120 ms au lieu de 300.
- **8.3.6** Le surligneur : à Valider, la ligne de navigation et l'onglet de chaque artefact validé reçoivent `sun-tint` qui s'estompe en `dur` × 4 (`box-shadow` interne, aucune couleur de statut touchée, rien en mouvement réduit).

Non touché, par choix : 8.3.1 à 8.3.5 (amplification, sans décision mais plus structurant), 8.4.1 à 8.4.4 (silhouette, décision PO).

### 8.7 Prototype de l'accueil « produit d'abord » (8.4.1), retiré le jour même

Prototypé dans la maquette le 2026-10-31 comme variante commutable (lien en haut de l'accueil et deux entrées dans « Maquette · états »), montré au product owner, puis **retiré à sa demande le même jour** : la revue continue sur l'accueil actuel, l'accueil « produit d'abord » sera construit plus tard, quand le produit sera plus mûr. La maquette locale ne contient plus que l'accueil « conversation d'abord ». Le correctif de la § 8.1.7 sur `askDraft` (focus à la fin de la transition) est conservé. Le patch complet du prototype est gardé hors vault, à côté de la maquette : `maquette/variantes/accueil-produit-d-abord.patch.py` (local, non versionné). Ce qui suit décrit ce qui a été montré, et vaut cahier des charges pour plus tard.

- **Reprises d'abord.** Un titre display « 5 choses vous attendent » (le nombre, pas une salutation), puis une liste calculée depuis les conversations et le vault, dans cet ordre : changements à relire (→ Relire, seul bouton principal), commits à publier (→ Ouvrir), stories bloquées (→ Ouvrir l'artefact), dernière conversation en cours (→ Reprendre), une feature prête sans conversation (→ Lancer, brouillon préparé), une feature dont toutes les stories sont terminées (→ Clore, brouillon préparé). Cinq lignes au plus ; état vide « Rien n'attend votre décision ».
- **Le champ en second**, à la largeur de la conversation, « Ou demandez autre chose… » ; les pastilles de suggestion disparaissent, remplacées par les reprises.
- **Le produit en chiffres**, pas l'outil : un seul indicateur kpi (« Features prêtes à livrer : 5 sur 13 »), deux barres empilées features et stories par statut avec légende mono, « 13 features · 85 stories · 260 artefacts ». Couleurs des segments [hypothèse] : terminées/validées `ink`, en cours `navy`, prêtes `navy-tint`, brouillons `line`, bloquées `red`. Les trois tuiles d'activité de l'outil sont masquées dans cette variante ; la bande d'activité reste, relabellisée « Activité du vault · 60 derniers jours ».
- Vérifié : bascule dans les deux sens, actions Relire (ouvre la relecture) et Lancer (brouillon dans la conversation), vault vide (retombe sur l'accueil conversation), aucune erreur de console.
- Reste à décider (8.4.1) : laquelle des deux devient l'accueil ; si c'est « produit d'abord », les règles de calcul des reprises deviennent une story (quelles conversations, quels statuts, quel ordre, combien de lignes) et la bande d'activité peut partir dans un écran dédié.

### 8.8 Essai de caractère (2026-10-31, soir)

Retour du product owner : les titres de section du menu latéral se distinguent mal de leurs lignes, et l'ensemble est « un peu ennuyeux ». Diagnostic : les titres étaient le texte le plus faible de l'écran (12 px, ink-muted, 500) sous des lignes en 14 px ink ; et la maquette appliquait la retenue du design system sans aucun de ses grands gestes (sun en aplat, display, illustrations d'agents, fonds teintés). Cinq pistes proposées ; quatre appliquées à l'essai, réversibles :

- **Titres de section** : étiquette mono 12 px conservée mais en `ink` et 600 ; chaque section reçoit 16 px d'air de part et d'autre d'un filet `line`. Les lignes ne changent pas.
- **Trois tons** : le menu latéral passe de `surface-soft` à `surface` plein, bord `line` ; lecture et conversation restent sur `background`. Les survols du menu deviennent `ink` à 7 % pour rester lisibles sur le taupe ; la ligne courante reste une carte blanche filetée.
- **Le lockup** : « agf-studio » en Bricolage 22 px avec le photon après le nom, comme la marque l'écrit ; seule occurrence du display sous h1, assumée comme wordmark. Le bouton Accueil garde le photon en rail replié et prend une icône maison en menu déplié. `white-space: nowrap`, le nom se tronque plutôt que de se couper au trait d'union.
- **Des agents visibles** (décision 5.5, à l'essai) : illustration à 28 px sur fond teinté à chaque tour de voix, 72 px sur la page Équipe des agents, 22 px dans la puce de mention qui prend la teinte de la voix. Teintes : Supervisor `photon-tint` / `photon-strong`, Product Manager `pink-tint` / `pink`, Business Analyst `cyan-tint` / `cyan-strong`, UX Designer `green-tint` / `green`, Architect `navy-tint` / `navy`, Developer `orange-tint` / `orange-strong` — des fonds clairs pour badges et nœuds, autorisés par le design system ; le texte prend la version forte (≥ 4,6:1).
- **Un moment sun par écran**, essayé puis **retiré le soir même à la demande du product owner** : l'ouverture de l'accueil était un aplat `sun` sur toute la largeur du panneau (grand champ, usage prévu par le design system ; ink lit dessus à 7,0:1), avec la date et l'espace en étiquette mono ink, le titre display 48 ink, et le champ de saisie (bord `ink`) qui chevauchait le bord inférieur de 36 px. La maquette est revenue à l'accueil précédent : titre display sur `background`, 12 vh d'air au-dessus, champ au bord `line-strong`, sans étiquette de date. Le sun reste réservé au bouton principal et au surligneur ; si un « moment sun » revient, ce sera plus petit (un bandeau, une carte), pas un aplat de panneau.
- Non appliqué : **l'ouverture typographique de chaque conversation** (l'intention en h2 display, la branche dessous).
- Vérifié : accueil (normal, vault vide, espace introuvable), conversation avec voix et mention, page des agents, rail replié ; aucune erreur de console.
- Après le retrait du sun, vérifié : accueil normal sans erreur de console ; les trois autres essais (titres de section, trois tons, lockup, agents visibles) restent en place.

### 8.9 Menu latéral : hiérarchie, ordre et icônes (2026-10-31, soir)

Retour du product owner après le retrait du sun : dans le menu latéral « tout est à la même taille, rien n'est reconnaissable » ; revoir l'ordre des sections, ce qui porte une icône et ce qui n'en porte pas.

**Relevé** `[observé]` (état par défaut, 272 px de large) :

- Quatre sections (Conversations, Connaissance 260, Livraison 98, Méthode repliée), en-tête mono 12 px 600 `ink` de 28 px, filet `line` entre sections.
- **Une seule ligne pour quatre natures.** Toute ligne est le même composant `.row` (30 px, sans 14 px 400 `ink`), qu'elle soit une conversation (ouvre un échange), un document vivant (ouvre une lecture), un groupe (déplie 9 à 82 enfants : Parcours, Opportunités, Décisions, Écrans, Sources, KPI), une capability ou une feature (déplie *et* ouvre), ou une page Méthode. Tout déplié, le menu compte 373 lignes sur 11 425 px.
- **Les marques de gauche n'obéissent à aucune règle.** Pastille de statut sur les documents vivants, les capabilities et les features ; rien devant les groupes de type, dont le texte s'aligne alors sur l'en-tête de section (« Capabilities » à 29 px du bord, « PRD » à 57) ; icônes dans la seule section Méthode (§ 9.3) ; chevrons retirés partout (`ICONS.chev = ''`), donc rien n'annonce ce qui se déplie ; la pastille creuse d'un brouillon (Architecture, Design, Experience, Glossaire) se lit comme une puce de liste, pas comme un statut.
- **La colonne de droite mélange quatre sens** dans le même mono 12 px `ink-muted` : total d'enfants (260, 14, 82), progression (3/14), date (29/10, hier), rien. « 29/10 » sous « 3/14 » se lit comme un ratio.
- **Le seul signal fort est le drapeau « À RELIRE »**, à juste titre ; mais c'est aussi la seule chose qui distingue une conversation d'un artefact.
- **L'ordre** est Conversations, Connaissance, Livraison, Méthode. La cible du design (`design#cp31`, `design#d14`) dit Méthode, Product Knowledge, Product Delivery, documents vivants en feuilles directes ; rien n'est décidé sur la place des conversations.
- **Le pli par défaut** ouvre Connaissance (11 lignes) et Livraison (14) : trente lignes à l'ouverture, au même niveau visuel, et deux sections sur quatre ont un compteur dans l'en-tête.

**Diagnostic.** Le menu liste quatre choses différentes avec un seul composant : on ne les distingue que par leur position. Le remède n'est pas d'ajouter des icônes, c'est une grammaire où chaque marque répond à une question et à une seule.

**Grammaire proposée** (règles, chacune appliquable séparément) :

1. **La marque de gauche dit la nature de la ligne.** Section : étiquette mono (inchangée). Ce qui se déplie : chevron 16 px `ink-muted` (rétabli, comme `design#cp30` le prévoit), nom en 600, compteur d'enfants à droite ; pas de pastille, un groupe n'a pas de statut. Artefact : pastille de statut 8 px, titre en 400 ; pas d'icône, le type est dit par le groupe au-dessus et par la clé. Conversation : ni pastille ni icône ; son état est le drapeau (à relire, à publier) ou rien. Page Méthode : icône trait 16 px, seules lignes à en porter, parce qu'elles sont des pages de l'outil et non des artefacts du produit. En une phrase : **une icône désigne une destination de l'outil, une pastille un statut d'artefact, un chevron ce qui se déplie, et rien d'autre.**
2. **La colonne de droite a un sens par section** : compte d'enfants pour les groupes, progression « faites/total » pour les features, date pour les conversations. Pour que la date ne ressemble plus à un ratio, l'écrire en mots ou en mois (« hier », « 29 oct. »), jamais « 29/10 ».
3. **Trois niveaux de texte au lieu d'un** : en-tête 12 mono 600 capitales ; ligne qui se déplie 14/600 ; feuille 14/400 ; métadonnées 12 mono `ink-muted`. Hauteurs inchangées (28 et 30 px) : la hiérarchie vient de la graisse, du chevron et du retrait de 14 px, pas de la taille.
4. **Capabilities et features restent des lignes doubles** (chevron à gauche, pastille, titre, compte) : elles se déplient et s'ouvrent ; le chevron prend le clic de pli, le reste de la ligne l'ouverture, comme aujourd'hui.
5. **Documents vivants** : cinq feuilles avec pastille, sous l'en-tête, sans groupe (`design#cp31`) ; la pastille `todo` passe d'un anneau de 1,5 px à un anneau de 2 px `line-strong` pour ne plus ressembler à une puce. Tranché le soir même par le product owner : les noms standard des fichiers source, comme la cible (PRD, ARCHITECTURE, DESIGN, EXPERIENCE, PRODUCT-GLOSSARY), pas des titres réécrits (« Glossaire »).
6. **Conversations** : le compte passe dans l'en-tête (« Conversations · 21 ») comme dans les autres sections, « Tout voir » reste en dernière ligne atténuée ; les trois lignes récentes gardent titre, drapeau et date.

**Ordre des sections** (décision PO, 8.9.1) :

- **A. Le travail d'abord** (recommandé pour la maquette) : Conversations (3 récentes) → Livraison (features en cours et prêtes en tête, terminées en queue) → Connaissance (documents vivants puis groupes repliés) → Méthode (repliée). En haut ce qui bouge cette semaine, en bas ce qui explique ; cohérent avec `design#d17` (le travail à reprendre précède le reste).
- **B. L'ordre de la méthode** (`design#cp31`, `design#d14`) : Méthode → Connaissance → Livraison, conversations en tête ou hors du menu. Lecture de haut en bas pour un nouveau membre ; coût : la section la moins consultée prend la première place.
- **C. Les conversations sortent du menu** : elles vivent dans le panneau de conversation et sur l'accueil (reprises de 8.4.1) ; le menu redevient l'arbre du vault, comme dans le front Angular. Coût : « à relire » n'est plus visible d'un coup d'œil tant que l'accueil ne le montre pas.

Rien n'est appliqué dans la maquette à ce stade : la grammaire (règles 1 à 6) peut l'être à l'essai, réversible, une fois l'ordre choisi.

**8.9.2 Proposition du product owner (même soir) : un menu « à la Claude ».** Un bloc d'actions fixes en tête, chacune avec son icône (Nouvelle conversation, Artefacts, Agents, Personnalisation, Repositories liés, Connaissances liées — cette dernière nouvelle), puis trois sections repliables dans cet ordre : Connaissance, Livraison, Conversations ; chaque en-tête de section porte à droite une commande de filtre (icône « lignes », comme le filtre des récents de Claude).

Lecture de la revue :

- **Ce que la proposition règle.** Elle applique d'elle-même la règle 1 : les icônes vivent toutes dans le bloc des actions (destinations de l'outil), l'arbre en dessous n'en a aucune, pastilles et chevrons suffisent. La section Méthode disparaît en tant que section : ses pages deviennent des actions, ce qui libère la place qu'elle occupait pour peu de consultations. L'ordre Connaissance puis Livraison est celui de la méthode (`design#cp31`, option B de 8.9.1). Le filtre par section correspond à ce que `design#cp30` prévoit déjà (un statut choisi ouvre les groupes qui en ont et masque les autres) et à la variable `shipFilter` restée sans usage dans la maquette ; il remplace « Tout voir » pour les conversations (filtre : à relire, à publier, en cours, toutes).
- **Ce qui coûte.** (a) Six actions fixes, c'est 180 px de chrome avant le premier contenu, dans une application qui a trois listes à montrer là où Claude n'en a qu'une ; avec Connaissance et Livraison ouvertes, Conversations tombe vers 1 200 px, hors écran sur un portable (zone de navigation ≈ 780 px). (b) Conversations en dernier, c'est le drapeau « à relire » qui quitte le premier regard : c'est aujourd'hui le seul signal d'attention du menu. (c) « Artefacts » est ambigu : la page Méthode « Artefacts et cycles de vie » ou un parcours de tous les artefacts ? (d) Un filtre caché derrière une icône s'oublie : il faut un état actif visible (icône `ink` et point, libellé du filtre dans l'en-tête, « 4 sur 14 »).
- **Ajustements proposés pour garder l'idée.** (1) Quatre actions au lieu de six : Nouvelle conversation, Rechercher (en ligne, comme Claude, à la place du champ : même ⌘K, 30 px au lieu de 36 + marges), Agents, Méthode (une page à onglets : artefacts et cycles de vie, personnalisation) ; Repositories liés et Connaissances liées ensemble dans une page « Connexions » ou dans le menu de l'espace (lockup), où le choix des repositories est déjà prévu. (2) Le compte des éléments à relire reste visible quand Conversations est repliée ou hors écran : un drapeau « 1 à relire » dans l'en-tête de section, et les reprises de l'accueil (8.4.1) quand elles existeront. (3) Pli par défaut : Connaissance repliée sur ses cinq documents vivants, Livraison ouverte sur les features en cours et prêtes (terminées derrière le filtre), Conversations ouverte sur trois lignes ; l'ensemble tient alors en ≈ 800 px. (4) La même commande de filtre pour les trois sections (icône 16 px `ink-muted`, visible au survol de l'en-tête et quand un filtre est actif), avec des valeurs propres à chaque section.
- **À consigner si retenu** : la cible `design#cp31` / `design#d14` (sections Méthode, Product Knowledge, Product Delivery) change ; Méthode devient des entrées d'actions, Conversations devient une section de l'arbre, et « Connaissances liées » est un nouvel objet à définir (espace Neurones lié ? sources ?). Décision design à écrire par le product owner.

**8.9.3 Appliqué à l'essai dans la maquette (2026-10-31, soir), avec les quatre ajustements, puis retouché sur les retours du product owner le même soir.** Réversible : la version précédente est gardée à côté de la maquette (`maquette/variantes/index.avant-8.9.3.html`, local) et le patch complet la régénère (`maquette/variantes/menu-a-la-claude-8.9.3.patch.py`).

- **Bloc d'actions** (seules lignes à icône, trait 16 px), séparé de l'arbre par un filet `line` : Nouvelle conversation (`⌘N`) ; Rechercher (`⌘K`) ; Vos agents (sans compteur, à la demande du product owner) ; Méthode, qui ouvre la page des cycles de vie coiffée d'un segment à deux onglets (Artefacts et cycles de vie, Personnalisation) ; **Connaissances reliées** (nom proposé pour la connaissance venue d'ailleurs ; autres noms possibles : Sources reliées, Connaissance connectée), qui ouvre une page à deux volets : Repositories (la page des repositories liés existante) et Neurones (vide : « Aucun espace Neurones n'est relié », ce qui sera relié reste à définir). **Les pages de l'outil n'ouvrent pas d'onglet** (décision PO du même soir : les onglets sont réservés aux artefacts) : Vos agents, Méthode, Connaissances reliées et la liste des conversations s'affichent dans le lecteur sans entrer dans la barre d'onglets ; leur seul titre est le h1 de la page (un fil d'Ariane dans la barre a été essayé et retiré : « un seul titre »), les onglets d'artefacts restent visibles et aucun n'est marqué actif ; on quitte la page en ouvrant un artefact, une conversation ou l'accueil. La page des agents s'intitule « Vos agents », comme son entrée. Au passage : l'onglet d'artefact est cliquable sur toute sa surface (titre, clé, marges), et non plus sur le seul titre `[observé]` ; la croix garde son rôle. Le segment d'une page à deux volets change le volet en place. Seule la relecture d'une conversation garde un onglet. L'entrée Repositories liés quitte le menu de l'espace pour n'avoir qu'un chemin. Aucune ligne d'action ne porte de compteur. La section Méthode disparaît.
- **La recherche au premier plan** : Rechercher et `⌘K` ouvrent une boîte centrale modale (640 px, 12 vh du haut, voile `ink` 20 %) : un champ 16 px, une liste de résultats (conversations par titre, trois au plus ; artefacts par clé ou titre, huit au plus ; pastille, titre, clé mono), `↑ ↓` pour choisir, `⏎` pour ouvrir, Échap pour fermer ; vide, elle propose les trois conversations récentes et les cinq documents vivants. Plus de champ de recherche dans le menu latéral.
- **Arbre** : Connaissance, Livraison, Conversations, trois `details` ouverts par défaut, dans un seul défilement (le partage de hauteur avec un défilement par section a été essayé et retiré à la demande du product owner). **Sans chevron** : la graisse 600 des lignes qui se déplient suffit ; le clic sur une capability ou une feature ouvre l'artefact et déplie, le clic sur un groupe de type déplie.
- **Grammaire** (8.9, règles 1 à 6, hors chevrons) : pastille `todo` en anneau de 2 px ; dates des conversations en mots ou en mois (« hier », « 29 oct. ») ; compte des conversations dans l'en-tête, « Tout voir » retiré ; documents vivants nommés par leur nom source (PRD, ARCHITECTURE, DESIGN, EXPERIENCE, PRODUCT-GLOSSARY).
- **Filtre par section** : icône « lignes » 16 px `ink-muted` à droite de l'en-tête, visible au survol, au focus et quand un filtre agit (icône `ink` et point `navy`) ; menu compact à choix unique (176 px, lignes de 26 px, sans titre), à la taille du menu latéral. Connaissance : Tout, Brouillons et propositions, Prêts et validés, En cours, Terminés, Bloqués, Retirés (familles de `design#cp1`) ; un filtre actif ouvre les groupes qui ont des artefacts de ce statut et masque les autres (`design#cp30`). Livraison : En cours et prêtes (défaut), Bloquées, Terminées, Brouillons, Toutes. Conversations : Récentes (défaut, trois lignes), À relire, À publier, En cours, Toutes. Quand un filtre agit, l'en-tête dit « 9 sur 13 » ; le compte de Livraison devient un compte de features (13), non plus features et stories (98). Le choix est conservé par navigateur (`store`).
- **Le drapeau de l'en-tête Conversations** (« 1 à relire », sinon « n à publier ») apparaît quand ce qui attend n'est pas sous les yeux : section repliée ou conversation hors filtre ; il disparaît quand la ligne est visible, pour ne pas doubler le drapeau de la ligne. Conversations étant en dernier, il peut se trouver sous le pli sur un petit écran : accepté par le product owner.
- **Raccourcis** : `⌘N` nouvelle conversation (ajouté à la feuille `?`). Dans Chrome et Edge sur macOS, `⌘N` est réservé par le navigateur (nouvelle fenêtre) et ne peut pas être intercepté par une page web : il fonctionnera dans une application de bureau ou une PWA installée, pas dans un onglet ; à garder en tête pour le front (`⌘⇧O` est l'alternative courante des assistants).
- **Agents** (8.8, retouche) : le disque teinté derrière les illustrations (28 px dans les tours de voix, 72 px sur la page Équipe, 24 px dans la liste de mention) est retiré, illisible en petit ; la puce de mention garde sa teinte de voix. Le product owner est ouvert à une refonte des illustrations d'agents, plus colorées et plus lisibles : travail à part (six SVG dans `maquette/agents/`).
- Vérifié : accueil, filtres des trois sections dans les deux sens, boîte de recherche (ouverture au clic et au clavier, saisie, flèches, Entrée, Échap), `⌘N`, lignes du bloc d'actions, pli et dépli de Conversations, page Méthode et ses deux onglets, menu de l'espace, vault vide puis rétabli ; aucune erreur de console.
- **Reste au product owner** : garder cet ordre (Conversations en dernier) ; le nom définitif de « Connaissances reliées » et ce que l'onglet Neurones reliera ; le compte d'en-tête de Livraison (features seules ou features et stories) ; si l'essai est retenu, écrire la décision design qui remplace `design#cp31` / `design#d14` (Méthode en actions, Conversations dans l'arbre, recherche modale).

### 8.10 Refonte des illustrations d'agents : trois directions à comparer (2026-10-31, soir)

Suite de 8.9.3 : les disques teintés retirés, les illustrations restent illisibles en petit. Cause `[observé]` : les six SVG ont un cadre de 250 × 317 (place pour les accessoires des humeurs) et la maquette les pose dans des boîtes carrées (`object-fit: contain`) ; à 22 px le corps fait 7 px de haut et le photon 2 px ; et les corps sont en teinte claire de la couleur de rôle (`#cfefca`, `#ffefad`, `#b7c2da`…), qui se confond avec `surface`. Trois directions dessinées pour les six agents en humeur *rest*, sans toucher `index.html` ni `agents/*.svg` :

- fichiers : `maquette/agents/variantes/<direction>/agf-*.svg`, régénérés par `maquette/variantes/agents-refonte-8.10.py` (qui imprime aussi le relevé de contraste) ;
- page de comparaison : `maquette/agents-variantes.html` (port 4301), section « refonte » en tête : les trois directions à côté des illustrations actuelles, à 72, 28 et 22 px, sur `background` puis sur `surface`, nom et rôle dessous ; table de contraste ; puces de mention et tour de voix en contexte. Les quatre essais de fonds et cadres de 8.8 restent dessous. La version précédente de la page est gardée (`maquette/variantes/agents-variantes.avant-8.10.html`).

Couleurs de rôle employées (table § 4.2, pleines et non en teinte) : Product Manager `sun`, Business Analyst `navy`, UX Designer `pink`, Architect `cyan`, Developer `orange` ; **Supervisor en `arch-agent` `#379827`** (le vert des nœuds d'agents dans les schémas) et non `photon`, pour que l'œil reste le seul photon pur de l'illustration. Les trois directions partagent un cadre carré, l'œil-hublot inchangé (lunette `surface`, pupille `ink`, disque `photon`, reflet blanc) et le contour `ink`.

1. **Capsule saturée** (`capsule-saturee`). La géométrie de `rest.svg` à l'identique : capsule, mains flottantes, ombre de vol (rapprochée du corps), œil aux proportions du design system ; seuls le corps et les mains prennent la couleur de rôle pleine, avec le côté ombré en `ink` à 22 %. **Règle pliée** : « No other colour enters an illustration », déjà pliée par la décision 5.5 ; rien d'autre. Lisibilité : à 22 px la couleur fait tout le travail, le photon reste un point de 3 px ; à 72 px c'est l'agent du design system, en couleur.
2. **Silhouette** (`silhouette`). Une capsule plus trapue qui remplit le cadre de 64, l'œil agrandi (photon de 4 px à 22 px, 5 px à 28, 14 px à 72), les mains rentrées sur les flancs, pas d'ombre de vol, et un pictogramme de rôle sur le bas du corps : étoile (Supervisor), liste cochée (Product Manager), barres (Business Analyst), crayon (UX Designer), briques (Architect), chevrons (Developer). Le pictogramme est en `ink` quand il contraste à 3:1 sur le corps (sun, cyan, orange), en blanc sinon (navy, pink, vert du Supervisor). **Règles pliées** : la couleur (idem 1) ; les proportions de l'agent (œil agrandi, mains collées au corps, plus de vol — le design system dit que l'agent « always hovers ») ; « props and marks are drawn in ink only » pour les trois pictogrammes blancs. Lisibilité : la meilleure à taille égale parmi les directions qui gardent un personnage ; le pictogramme lit à 72 px et donne un second indice sans la couleur (daltonisme, impression), pas à 22 px.
3. **Œil-hublot** (`oeil-hublot`). L'agent réduit à son œil : un disque de la couleur de rôle, la lunette `surface`, la pupille `ink`, le photon, qui occupe tout le cadre. **Règles pliées** : la couleur (idem 1) ; l'agent n'est plus une capsule (le design system le définit par son corps, ses mains et son vol) ; la couleur de rôle touche la lunette de l'œil, même si le disque photon n'est pas recoloré. Lisibilité : la meilleure en absolu (photon de 6 px à 22 px) et la plus colorée ; mais plus de personnage, et sans pictogramme la couleur est le seul indice.

**Contraste** `[mesuré]` (WCAG, corps sur `background` / `surface`, seuil 3:1 pour un graphique porteur de sens) : navy 9,7 / 8,7 ; pink 5,0 / 4,5 ; arch-agent 3,7 / 3,3 ; orange 2,9 / 2,7 ; cyan 2,9 / 2,6 ; sun 1,5 / 1,35. Pour sun, cyan et orange, c'est le contour `ink` (10,4:1 sur blanc) qui porte la forme, comme pour le bouton principal `sun` ; le photon reste lisible partout parce qu'il est posé sur la pupille `ink`, jamais sur le corps. Pictogrammes de la direction 2 : `ink` sur sun 7,0, sur cyan 3,6, sur orange 3,6 ; blanc sur navy 9,7, sur pink 5,0, sur arch-agent 3,7.

**Humeurs.** Seule *rest* est dessinée. La maquette affiche hello (Supervisor), presenting (Product Manager), thinking (Business Analyst), happy (UX Designer), rest (Architect), idle (Developer) : appliquer une direction demande de redessiner ces cinq humeurs dans son langage. La direction 1 garde tous les leviers du design system (paupières, regard, mains, inclinaison, hauteur de vol) ; la 2 garde paupières, regard, inclinaison et mains, perd le vol ; la 3 ne garde que paupières et regard.

**Recommandation de la revue** : la direction 2 (silhouette) pour les trois tailles de la maquette, parce qu'elle est lisible à 22 et 28 px tout en restant le personnage du design system (capsule, œil-hublot, photon), et qu'elle est la seule à offrir un second indice que la couleur ; la 1 est la bonne réponse si le product owner veut rester au plus près du design system, au prix de la lisibilité en conversation ; la 3 est à garder comme repli pour une icône de favori ou un état réduit, pas comme illustration.

**Décision du product owner (même soir) : la direction 1, sous sa forme la plus simple** — garder les six illustrations actuelles telles quelles, humeurs comprises (hello, presenting, thinking, happy, rest, idle), et remplacer la teinte claire du corps et des mains par la couleur de rôle pleine, le côté ombré par la couleur de rôle mêlée d'`ink` à 22 % ; cadre, œil, mains, ombre de vol et accessoires inchangés. Appliqué dans `agents/agf-*.svg` par `maquette/variantes/agents-saturation-8.10.py` ; les originaux sont gardés dans `agents/variantes/originaux/`. Couleurs appliquées : Supervisor `arch-agent` `#379827`, Product Manager `sun`, Business Analyst `navy`, UX Designer `pink`, Architect `cyan`, Developer `orange` (les points 2 et 3 ci-dessous restent ouverts, la maquette suit la recommandation en attendant), **puis désaturées de 30 % à la demande du product owner** (saturation HLS × 0,7, luminosité inchangée : `#438738`, `#d9b626`, `#2d477a`, `#b24d6c`, `#2294be`, `#c77623`) ; ce sont donc des dérivés des jetons, pas les jetons eux-mêmes : à consigner dans la règle « Agents of the method » si l'essai est retenu. Les trois directions dessinées restent sur `agents-variantes.html` comme référence.

Deux retouches demandées dans la foulée : **le cadre et l'ombre** — le cadre de 250 × 317 est remplacé par **un seul carré de 208 pour les six agents, centré sur le pivot de la capsule** (98 au-dessus, 110 dessous), de sorte que le corps a la même taille et la même place dans chaque boîte quel que soit l'agent ou son humeur (la première version, un cadre serré par agent, rendait le Business Analyst plus petit à cause de sa bulle : refusée) ; l'ombre de vol est la même pour tous, 8 unités sous le bas de la capsule, 12 de demi-hauteur ; les accessoires qui dépassaient sont ramenés dans le cadre sans toucher au corps : bulle du Business Analyst réduite de moitié autour de son point d'attache, tableau du Product Manager rapproché et réduit à 80 %, confettis du Developer resserrés à 66 % ; le cadre du Supervisor est décalé de 8 vers la droite pour sa main levée. `maquette/variantes/agents-cadrage-8.10.py`, à lancer après le script de saturation. **Les mentions passent en kebab-case minuscule** (décision PO) : `@supervisor`, `@product-manager`, `@business-analyst`, `@ux-designer`, `@architect`, `@developer`, dérivées du titre du rôle ; la page Vos agents, la liste de complétion (qui montre le handle, puis prénom et rôle), l'analyse des messages et la voix prise par le super agent suivent. **Le Developer ne dort plus** : l'humeur idle (l'agent endormi) est exclue par le product owner ; le Developer prend celebrate (bras levés, confettis), tirée du fichier générique `celebrate.svg` mise aux couleurs du rôle ; `MOOD` de la maquette et la page des variantes suivent.

**Reste au product owner** :

1. ~~La direction (1, 2 ou 3), ou un panachage~~ Tranché : direction 1, illustrations actuelles saturées : 2 à 22 et 28 px dans la conversation, 1 à 72 px sur la page Équipe des agents.
2. Supervisor en `arch-agent` plutôt qu'en `photon` (écart à la table de § 4.2, qui protège l'œil).
3. Product Manager en `sun` (le garde-fou de § 4.2 : pas de sun à côté d'un bouton principal sun au-dessus de la taille d'une mention ; aujourd'hui le bouton principal est `navy`, décision 5.1 en attente) ou en `green` `#10833b`.
4. Si direction 2 : accepter les pictogrammes blancs sur les corps sombres, ou s'en passer (couleur seule).
5. ~~Une fois la direction choisie : redessiner les cinq autres humeurs, remplacer les six SVG de `agents/`~~ Fait par saturation des SVG existants ; reste à écrire la règle « Agents of the method » du design system (§ 4.2) avec la table de couleurs et ses deux garde-fous.

### 8.11 Passe finale (2026-10-31, fin de soirée)

Relecture de toute la maquette après les décisions du soir (8.8 à 8.10), écran par écran dans le navigateur : accueil, conversation avec voix et mention, relecture des changements, artefact à onglets, page Conversations, Vos agents, Méthode et ses deux volets, Connaissances reliées et ses deux volets, boîte de recherche, vault vide, espace introuvable, rail replié, menu « Tous les onglets », largeur téléphone (accueil et tiroir de navigation). Aucune erreur de console. Trois restes corrigés : l'infobulle du menu de l'espace parlait encore des repositories ; la page Conversations et le menu de l'en-tête de conversation écrivaient encore les dates « 29/10 » (désormais « 29 oct. » partout, règle 8.9.2) ; la page des variantes d'agents décrivait encore les corps en teinte claire et le cadre 250 × 317.

**État de la maquette en fin de soirée** (tout est régénérable : `variantes/menu-a-la-claude-8.9.3.patch.py` depuis `variantes/index.avant-8.9.3.html` pour la page ; `agents-saturation-8.10.py` puis `agents-cadrage-8.10.py` depuis `agents/variantes/originaux/` pour les illustrations) :

- Menu latéral : bloc d'actions à icônes (Nouvelle conversation `⌘N`, Rechercher `⌘K`, Vos agents, Méthode, Connaissances reliées), filet, puis Connaissance / Livraison / Conversations dans un seul défilement, sans chevron, documents vivants sous leur nom source, filtre compact par section, drapeau « n à relire » dans l'en-tête quand la ligne n'est pas visible.
- Pages de l'outil sans onglet, un seul titre ; onglets réservés aux artefacts (et à la relecture), cliquables sur toute leur surface ; recherche en boîte centrale.
- Agents : illustrations actuelles, couleurs de rôle désaturées de 30 %, cadre commun centré sur la capsule (même taille de corps partout), sans disque teinté, Developer en celebrate ; mentions `@product-manager` en kebab-case.
- Accueil « conversation d'abord », sans aplat sun.

**Décisions encore ouvertes pour le product owner**, consolidées :

1. L'ordre des sections (Conversations en dernier) et l'écriture de la décision design qui remplace `design#cp31` / `design#d14` (Méthode en actions, Conversations dans l'arbre, recherche modale, pages de l'outil hors onglets).
2. Le nom définitif de « Connaissances reliées » et ce que le volet Neurones reliera.
3. Le compte d'en-tête de Livraison : features seules (13, aujourd'hui) ou features et stories (98).
4. Les couleurs d'agents : Supervisor en vert `arch-agent` plutôt qu'en photon ; Product Manager en sun malgré le garde-fou du bouton principal ; et la règle « Agents of the method » du design system, avec la dérivation « jeton désaturé de 30 % ».
5. `⌘N` : réservé par Chrome et Edge sur macOS ; à confirmer pour le front (application de bureau ou PWA), sinon prévoir `⌘⇧O`.
6. Toujours en attente des passages précédents : navy ou sun comme accent de travail (5.1), couleurs git du diff (5.4), accueil « produit d'abord » (8.4.1, patch gardé).

## 9. Polices, tailles et couleurs : revue de cohérence (2026-10-31)

Relevé sur la feuille de style de la maquette (898 règles) et sur les écrans rendus (recensement des styles calculés de chaque nœud texte de l'accueil), avant correction.

### 9.1 Ce que le relevé montre

- **Une échelle fantôme.** Le design system donne 12 (label), 14 (small, code), 16 (body), 22 (h2), 32 (h1), 40 (kpi), 48 (display). La maquette en utilisait quatorze : 12, 13, 14, 15, 16, 17, 18, 20, 22, 24, 30, 32, 40, 48. Le 13 px était presque aussi fréquent que le 14 (38 règles contre 40) : boutons, onglets, lignes d'outils, événements, métadonnées, blocs de code. Le 15 servait à la prose de l'agent (le message de l'utilisateur étant en 16), le 17 au champ de l'accueil, 18/20/24 à des titres intermédiaires sans rang défini.
- **Le style display dilué.** Bricolage Grotesque, réservée au display, au h1 et au h2, portait aussi le nom de l'espace (15 px), le titre d'un formulaire (16), des h3 (18), des titres d'état (20) et d'agents (17). À ces tailles la police perd ce qui la distingue, et la signature des vrais titres s'affaiblit.
- **Les graisses sont justes** : 400 texte, 500 étiquettes mono, 600 titres et emphase, 700 réservé au display. Rien à changer.
- **Le mono est le visage du produit** : 80 règles, pour les identifiants, les nombres, les étiquettes, les chemins, les diffs. C'est cohérent avec « numbers first » et c'est ce qui distingue la maquette d'un assistant. À garder, mais le 12 px sans (dates du menu latéral, légendes, drapeaux « à relire », notes de bas de page) brouillait la règle « 12 px = étiquette mono ».
- **Les couleurs : navy fait trop de métiers.** 78 règles en navy : liens et anneau de focus (son rôle dans le design system), mais aussi soulignement de l'onglet actif, étape courante d'un stepper, carte sélectionnée, roues de chargement, poignée de redimensionnement. `ink` apparaît 72 fois, `ink-muted` 111 : le texte secondaire domine le texte principal, et le nom de l'agent lui-même était en gris. Sun (3), sun-tint (4), photon (3) sont tenus : le bouton principal, le surligneur, la présence de la marque.
- **Les contrastes tiennent partout** (calcul sur les valeurs du design system) : ink/background 10,4:1 ; ink-muted/background 5,4:1, /surface 4,9:1, /surface-soft 5,2:1 ; navy/background 9,7:1, /navy-tint 7,6:1 ; ink/sun 7,0:1 ; ink/sun-tint 9,3:1 ; red/red-tint 5,3:1 ; photon-strong/photon-tint 4,7:1 ; orange-strong/orange-tint 4,6:1. Seul `line-strong` sur fond (3,7:1) reste sous 4,5:1 : il ne porte que des bordures et des icônes, jamais du texte.
- **Les hauteurs de commande variaient** : boutons 30 px, boutons de la barre de changements 28, pastilles et boutons-icônes 32, champs 36.

### 9.2 Le système retenu

| Rôle | Police | Taille / interligne | Graisse | Usage |
|---|---|---|---|---|
| display | Bricolage | 48 / 1,05 | 700 | Le titre de l'accueil, un par écran |
| h1 | Bricolage | 32 / 1,15 | 600 | Titre d'un artefact ou d'une vue |
| h2 | Bricolage | 22 / 1,25 | 600 | Sections d'un artefact, titres d'état, « Le produit », « Activité » |
| h3 | Hanken | 18 / 1,3 | 600 | Sous-sections, titres de cartes, états vides |
| body | Hanken | 16 / 1,5 | 400 | Prose, messages des deux voix, champs de saisie, reprises |
| small | Hanken | 14 / 1,45 | 400 | Boutons, onglets, lignes d'outils, événements, métadonnées lisibles |
| label | JetBrains | 12 / 1–1,3 | 500 (400 pour les dates) | Étiquettes, dates, compteurs, drapeaux, légendes, notes |
| code | JetBrains | 14 / 1,5–1,6 | 400 | Blocs de code, lignes de diff, identifiants dans la prose |
| kpi | JetBrains | 40 / 1 | 500 | Le seul chiffre mis en avant d'une vue |

Règles qui vont avec : Bricolage à partir de 22 px seulement ; aucune taille hors table ; une hauteur de bouton (32 px) pour boutons, pastilles et boutons-icônes, 36 px pour les champs ; `navy` pour les liens, l'anneau de focus et la première série de graphique, rien d'autre ; `ink` pour la sélection, l'onglet actif, l'étape courante, les roues ; `ink-muted` pour la métadonnée seulement, jamais pour le nom de qui parle ni pour un libellé d'action ; `sun` pour le seul bouton principal et le surligneur `sun-tint` ; `photon` pour la présence de la marque et de l'agent, jamais animé ; `red` pour bloqué et les erreurs (et le retrait du diff, décision 5.4).

### 9.3 Corrections appliquées à la maquette

- Suppression des 13, 15, 17, 24 et 30 px : 39 règles sans passent à 14, 10 règles mono à 12, 6 règles de code et de diff à 14 ; la prose de l'agent passe à 16 comme celle de l'utilisateur, le champ de l'accueil à 16, le `.greet` mobile à 32, les sous-listes de la prose reprennent la taille et la couleur du corps.
- Bricolage retirée sous 22 px : nom de l'espace, sélecteur d'espace, titre de formulaire, h3 de la prose, titres d'agent, de carte et d'état vide passent en Hanken 600 ; les titres d'état et de type passent à 22 ; le titre de la relecture (`.rf .rh`) passe en 600 Hanken.
- Une hauteur de bouton : `.btn` 32 px, la réduction à 28 px dans la barre de changements est retirée.
- Rôles de couleur : onglet actif, étape courante, carte sélectionnée, roues de chargement et poignée passent de navy à ink ; le nom « Super agent » passe en ink 600, la voix reste en ink-muted.
- 12 px = mono : dates et « il y a » des menus et du menu latéral, drapeaux « à relire » / « à publier » (mono 500, capitales), légendes des graphiques, notes de bas de page, chemins, résultats d'outils, « Tout ouvrir », étapes de publication ; le segment de vue passe à 14. Restent en sans 12 px : les initiales de l'avatar, l'infobulle, les libellés verticaux des bandes latérales, la barre mobile et les textes des SVG de graphe, par lisibilité.
- Menu latéral, section Méthode : mêmes composants que les trois autres sections (en-tête 28 px, lignes 30 px, 14 px) mais lignes nues, donc rythme différent. Les quatre lignes reçoivent une icône trait 1,5 px de 16 px (équipe, cycle, curseurs, repository) centrée sur l'axe des points de statut des autres lignes, et un compteur mono à droite là où il existe (agents, types d'artefacts, repositories liés) ; l'en-tête reste sans compteur, comme Conversations.
- Vérifié dans le navigateur, sans erreur de console : recensement de l'accueil après correction : sans 14 (387 nœuds), mono 12 (392), sans 16 (16), display 22 (2), display 48 (1), mono 40 (1), sans 18 (1). Plus aucun 13 ni 15.

### 9.4 Ce qui reste au product owner

- **Navy ou sun comme accent de travail** (décision 5.1). Après correction, navy ne porte plus que les liens, le focus, les points de statut « prêt/actif » et les séries de graphique : la question est désormais propre.
- **La densité de texte secondaire.** `ink-muted` reste très présent (menus, métadonnées, traces). C'est voulu pour une application dense, mais un passage écran par écran pour promouvoir en `ink` ce qui est lu, et pas seulement balayé, reste à faire avec les écrans finaux.
- **Les couleurs de rôle des agents** (décision 5.5) et **les couleurs git du diff** (5.4) : inchangées, en attente.
```
