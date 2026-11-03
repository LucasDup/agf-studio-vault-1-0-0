# Historique : design

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

Origine : design · replaced · 2026-10-29 · product owner d’agf-studio · r1
- **d13** · 2026-10-23 · La coque de l'application est un bandeau en tête de chaque écran d'un espace `[hypothèse]` : à gauche le lockup « Agentic Factory » en Bricolage Grotesque 700 suivi du photon, puis le trigramme de l'espace en `label` (`ink-muted`) ; la navigation de l'espace de cp12 en `body-strong` ; à droite la progression en version courte quand elle existe (cp24) ; le bandeau est séparé du contenu par un filet `line` et le contenu tient dans `content-max-w` centré ; la coque garde le point de sortie du routeur, donc rien ne se redessine d'un écran à l'autre. Elle n'a aucune barre latérale, et le lockup et le photon suivent src-005 (section Brand architecture : le photon ne change jamais de couleur et ne s'anime pas). La largeur du panneau latéral (design#q16) et le mode sombre (design#q17) restent ouverts.
  - Raison : cp12 dit déjà « bande de liens au-dessus du contenu » et laisse la forme ouverte (experience#q14) ; le changement 2 de l'audit en a besoin pour ne plus avoir d'écran sans repère. Ce qui renverserait la décision : le product owner qui préfère une barre latérale, ou une navigation de plus de six liens (sc-013, sc-016) que la bande ne tient pas à 1280 px.
  - Décidé par : UX Designer
  - Remplacée par : design#d14

Origine : design · corrected · 2026-10-29 · UX Designer · r1
- **d14** · 2026-10-29 · [déclaré] La cible visuelle répartit l’espace entre un arbre à gauche, les artefacts à onglets au centre et le chat à droite, avec possibilité de masquer puis rouvrir les deux derniers panneaux. La navigation distingue Méthode, Product Knowledge et Product Delivery et rend la recherche accessible. Un accès en bas à droite permet de rouvrir le chat masqué. Cette composition remplace l’hypothèse sans barre latérale ; la marque et les tokens existants sont conservés. Les dimensions, l’apparence des nouveaux contrôles et leur disposition détaillée restent à concevoir.
  - Raison : Direction et comportement choisis par le product owner le 2026-10-29 pour retrouver les artefacts et garder le fil du travail avec l’agent. Aucun nouveau token ni dimension n’a été choisi pendant cette séance.
  - Remplace : design#d13
  - Décidé par : product owner d’agf-studio

Origine : design · replaced · 2026-11-02 · exécution headless · r1
- **d20** · 2026-10-29 · [déclaré] Les liens sortants et entrants et le graphe local de sc-005 rejoignent la navigation gauche existante, dans « Liens de cet artefact », repliable, identifié par le titre et la clé de l’artefact courant. Les listes précèdent le graphe. Arbre, recherche, Méthode, Product Knowledge et Product Delivery restent accessibles ; aucune quatrième colonne ni panneau de liens à droite. Changer d’onglet actualise ce contexte sans changer celui de la conversation ; masquer la lecture conserve sa dernière cible, et un espace sans artefact courant ne montre pas les liens d’un autre artefact. Sur grand écran, le corps bénéficie de toute la largeur ainsi libérée. À 700 px et moins, la commande de navigation existante montre la navigation gauche et son contexte ; sélectionner un artefact revient au lecteur. Navigation et lecture restent toutes deux accessibles par cette commande, avec focus utilisable. Entre 701 et 800 px, la navigation reste présente et le lecteur garde ses espacements compacts. Cette adaptation ne vaut que pour la composition lecture/navigation demandée : elle remplace ici l’ancienne exclusion sous 1280 px, sans promettre une refonte mobile générale. Le corps Markdown utilise la largeur disponible dans le panneau central, sans réserve latérale pour les liens ou le graphe et sans plafond de 72 caractères. Le lecteur a un remplissage intérieur `gutter` (24 px) au-delà de 800 px et `space-md` (16 px) à 800 px et moins, sur ses quatre côtés ; ces tokens existent déjà. La table source conserve ses identifiants entiers, par exemple cp1 ; si elle dépasse la largeur disponible, son défilement horizontal reste local et accessible au clavier.
  - Raison : F2 de revue 30 et nouvelle direction explicite de mission 36. Les tokens gutter=24 px et space-md=16 px sont présents dans le front. Le placement courant remplace la disposition historique à droite et la largeur de req-074#ac3 pour la nouvelle lecture ; ses autres comportements et les anciens critères de ftr-010 restent conservés. Aucune modification des ADR acceptées.
  - Décidé par : UX designer, correction auteur de mission 36
  - Remplacée par : design#d24

Origine : design · replaced · 2026-11-03 · UX designer, réconciliation des demandes du product owner · r1
- **d23** · 2026-10-31 · Le fichier de tokens du front (`src/tokens.css`) déclare désormais toute la palette du design system (photon-tint, photon-strong, cyan, orange, pink, green et leurs tint/strong, chart-context, chart-highlight, chart-band) aux valeurs de src-005, plus les ajouts d'agf-studio proposés au design system par la revue de la maquette (rampe de graphique chart-1 à chart-4, couleurs de diff diff-add/diff-del et leurs fonds, surface-soft, line-soft, durées dur/dur-fast et courbe ease). Aucun usage ne change : le diff du front reste en navy-tint et surface, le lanceur de conversation en navy, le seul bouton principal en sun ; `design.spec.ts` vérifie les valeurs et l'absence d'usage des couleurs de diff. Les tokens de dimensions de la coque de la maquette (rail-w, strip-w, pane-head-h, row-h, icon-btn) ne sont pas portés : le front n'a pas de rail. Décision du product owner.
  - Raison : la maquette validée le 2026-10-31 (`inbox/revue-app-agf-studio-2026-10-31/maquette/index.html`, revue dans `src-013`) et le front construit divergent sur quatre points : bouton principal sun partout contre navy comme accent de travail ; panneau de conversation permanent contre lanceur flottant ouvrant une colonne ; rail et onglets contre panneau de navigation avec recherche ; diff aux couleurs git contre navy-tint/surface. Porter les tokens arrête la divergence sur la couleur sans préjuger du reste : rejoindre la maquette est une refonte de coque, pas un restylage. Les quatre points et les huit choix de la § 5 de la revue restent au product owner ; ils relèvent de design#q15, design#q17, design#q25 et design#q26.
  - Alternatives écartées : porter aussi les usages de la maquette (diff git, bouton principal sun sur le lanceur) : écarté, ce sont des décisions ouvertes (design#q25). Ne rien porter et laisser la maquette seule porter la palette : écarté, les deux fichiers dérivent déjà. Faire de la maquette la source des tokens : écarté, req-068 fait du fichier de tokens du front le seul endroit où une valeur s'écrit.
  - À revoir le : à la réponse du product owner aux choix de la § 5 de la revue, au plus tard à la prochaine revue de design#d1.
  - Décidé par : product owner d'agf-studio
  - Remplacée par : design#d25

Origine : design · replaced · 2026-11-03 · UX designer, réconciliation des demandes du product owner · r1
- **d24** · 2026-11-02 · [déclaré] Les liens sortants et entrants et le graphe local de sc-005 restent dans la navigation gauche existante, dans « Liens de cet artefact », repliable et identifié par le titre et la clé de l’artefact courant. Le graphe interactif précède son complément de liens textuels accessibles, conformément à experience#d30 et sc-005#d4. Arbre, recherche, Méthode, Product Knowledge et Product Delivery restent accessibles ; aucune quatrième colonne ni panneau de liens à droite. Changer d’onglet actualise ce contexte sans changer celui de la conversation ; masquer la lecture conserve sa dernière cible, et un espace sans artefact courant ne montre pas les liens d’un autre artefact. Le corps bénéficie de la largeur ainsi libérée. La cible est le navigateur sur poste de travail uniquement (prd#d52) : les prescriptions spécifiques de navigation à 700 px et moins ne sont plus des obligations produit ni des critères de livraison. Le redimensionnement d’une fenêtre de bureau, l’accès aux commandes, le clavier et le focus restent dans le périmètre, sans nouvelle largeur minimale. Le corps Markdown utilise la largeur disponible dans le panneau central, sans réserve latérale pour les liens ou le graphe et sans plafond de 72 caractères. Les espacements existants gutter et space-md restent ceux des fenêtres de bureau ; leur adaptation ne vaut pas engagement de support mobile. La table source conserve ses identifiants entiers, par exemple cp1 ; son défilement horizontal reste local et accessible au clavier.
  - Raison : Confirmation directe du product owner : « No mobile, we don't want mobile » (prd#d52), déjà documentée par src-010. La décision remplacée est conservée dans l’historique ; les autres comportements de navigation, de lecture et d’accessibilité sont maintenus.
  - Remplace : design#d20
  - Décidé par : exécution headless
  - Remplacée par : design#d26

Origine : design · replaced · 2026-11-03 · UX designer, réconciliation des demandes du product owner · r1
- **d18** · 2026-10-29 · cp35 emploie diff2html 3.4.56 core unifié selon adr-017, avec fichiers et commandes natifs accessibles. Les ajouts sont marqués + et un fond navy-tint ; les retraits sont marqués − et un texte barré sur surface, sans couleur signifiant un jugement métier. Le patch original reste accessible. Retour à la lecture et navigation de fichiers selon sc-014 ; aucune extension à sc-006.
  - Raison : Choix délégué sur l’évaluation source du rapport 18 ; tokens existants, pas de nouvelle couleur.
  - Décidé par : UX designer
  - Remplacée par : design#d27

Origine : design · corrected · 2026-11-03 · - · r1
- **d27** · 2026-11-03 · [observé] La relecture durable présente des cartes de fichiers sources, des gouttières +/− et le patch complet ; la liste reste celle du manifeste. Ajouts et retraits emploient les fonds vert/rouge de la maquette et ne portent aucun jugement métier. Le diff source n’utilise pas le barré ; l’historique de mots le conserve pour les retraits, avec annonces textuelles. L’identité de la revue, son intégralité et les gardes d’accord exact restent inchangées.
  - Raison : Alignement demandé sur la maquette (src-010, src-013), réalisé et vérifié au front 4140e0b. Le lecteur durable conserve les parties non structurées et le texte source original ; l’historique ne perd pas le sens des retraits au profit de la seule couleur.
  - Remplace : design#d18
  - Décidé par : UX designer, réconciliation des demandes du product owner

## Questions ouvertes

Origine : design · answered · - · - · r1
- **q1** · 2026-10-20 · answered · Le design system de l'entreprise (Propulsion 8.1.0, déclaré obligatoire pour toute UI dans ck:6-developpement-frontend-angular@7599d1c) n'est pas utilisé : le produit s'appuie sur Angular Material 20.2 avec des tokens propres (bmad-ihm:frontend/package.json, bmad-ihm:frontend/src/styles.scss). Le produit relève-t-il de ce standard ? Si oui, quelle exception acter, avec sa raison et une date de revue, ou quelle migration prévoir ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : oui
  - Réponse : design#d1
  - Texte de la réponse : agf-studio emploie le design system « Agentic Factory » à la place du design system de l'entreprise (Propulsion), à titre d'exception ; le design est réécrit sur lui le 2026-10-20 et ne reprend plus les tokens du code hérité. Décision du product owner, [déclaré].

Origine : design · dropped · - · - · r1
- **q2** · 2026-10-20 · dropped · Les tokens du code portent les noms de Material 3 et du produit (md-sys-color-primary, bmad-ground, space-4), alors que la convention de la méthode demande un préfixe de groupe (couleur-, espace-, rayon-, ombre-) pour un token propre au produit. Faut-il garder les noms du code, que les builders et les tests retrouvent dans le CSS, ou renommer ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Question sur les noms des tokens du code hérité (Material 3, bmad-ground) : le design repose désormais sur les tokens du design system Agentic Factory, qui gardent leur nom ; les tokens du code ne sont plus le design (design#d1).

Origine : design · dropped · - · - · r1
- **q3** · 2026-10-20 · dropped · Quelle typographie fait foi ? La spécification UX donne des graisses (600 et 400) et des interlignages en pixels (44 px pour 36 px, 24 px pour 16 px), alors que le code ne définit que des rapports d'interlignage (1,5 et 1,6), aucune graisse dans les tokens, et écrit en dur des tailles propres aux écrans (26, 15, 11 et 28 px) dans bmad-ihm:frontend/src/styles/patterns.scss. Les rôles typographiques manquants (titres de section, surtitre, valeur d'indicateur) doivent-ils devenir des tokens ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Question sur la typographie du code hérité (Inter, tailles écrites en dur) : la typographie vient désormais des styles nommés du design system Agentic Factory (Bricolage Grotesque, Hanken Grotesk, JetBrains Mono) ; ce que ce design system laisse sans style est repris par de nouvelles questions.

Origine : design · dropped · - · - · r1
- **q4** · 2026-10-20 · dropped · Des couleurs sont écrites en dur hors des tokens, alors que la spécification et la gouvernance des tokens l'interdisent : pastilles de rôle (#37474F, #1B5E20, #BF360C, #4A148C), états de chaîne (#D1FAE5, #065F46, #FEE2E2, #7F1D1D, #F3F4F6, #374151), fond du panneau d'historique (#fbfcfe). Faut-il les promouvoir en tokens, et les pastilles de rôle gardent-elles des couleurs hors de la palette ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Question sur les couleurs écrites en dur dans les composants du code hérité (pastilles de rôle, états de chaîne) : ces composants ne font plus partie du produit (rôles et chaîne de preuve hors périmètre, prd#d2) et toute couleur du design vient de tokens nommés du design system.

Origine : design · dropped · - · - · r1
- **q5** · 2026-10-20 · dropped · Quels rayons de coin font foi ? La spécification fixe 8 px pour les cartes et 12 px pour les boutons, alors que le code écrit en dur 8 px sur les boutons du produit, 12 px sur les cartes et tables, 14 px sur la feuille de contenu et 999 px sur les pastilles (bmad-ihm:frontend/src/styles/patterns.scss, bmad-ihm:frontend/src/app/shared/components/app-shell/app-shell.component.scss).
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Question sur les rayons de coin du code hérité (8, 12, 14 px) : les rayons viennent désormais du design system Agentic Factory (0, 4, 8 et 999 px) ; son ambiguïté sur la forme d'un tag est reprise par une nouvelle question.

Origine : design · dropped · - · - · r1
- **q6** · 2026-10-20 · dropped · Quelle taille minimale pour les cibles cliquables ? La spécification annonce 44 px par 44 px pour l'accessibilité et 40 px de hauteur minimale pour les boutons, alors que le bouton du produit mesure 36 px de haut (bmad-ihm:frontend/src/styles/patterns.scss).
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Question sur la taille des cibles cliquables du bouton du code hérité (36 px contre 44 px de la spécification UX) : ce bouton et cette spécification ne sont plus la source ; le bouton du design system mesure 36 px, et la cible tactile n'est pas un sujet d'un outil de poste de travail (experience, Fondations).

Origine : design · corrected · - · - · r1
- **q16** · 2026-10-20 · open · Quelle largeur pour le panneau latéral de la page d'un artefact (liens et graphe local), peut-il se replier, et que devient-il quand la fenêtre est étroite ? Le design système ne donne que ses fonds, son filet et son rayon (cp4).
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non

Origine : design · corrected · - · - · r1
- **q10** · 2026-10-20 · open · Les six familles de pastilles (À venir, Prêt, Actif, Bloqué, Terminé, Retiré) distinguent-elles assez les 14 statuts ? Faut-il distinguer « Prêt » de « Actif » d'un coup d'œil, in-progress peut-il prendre photon (le design system le range sous « en bonne voie »), et quel rang pour promoted, statut calculé d'une opportunity que resolve.py ne liste pas ? Le rangement vient d'une analyse de la coordination, pas d'une source du design system [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non

Origine : design · answered · - · - · r1
- **q7** · 2026-10-20 · answered · Quelle date de revue pour l'exception au design system de l'entreprise (design#d1) ? La convention de la méthode veut une date « À revoir le » sur une exception ; le cadrage acte l'exception sans date de revue [déclaré], et aucune source n'en donne.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : design#d3
  - Texte de la réponse : L'exception au design system de l'entreprise (design#d1) est revue le 2027-01-31 `[déclaré]` (product owner d'agf-studio, 2026-10-21)

Origine : design · answered · - · - · r1
- **q8** · 2026-10-20 · answered · Un tag de frontmatter a-t-il un coin de 4 px (radius-sm) ou en pilule (radius-full) ? Le design system donne radius-sm aux badges dans son tableau de rayons et radius-full aux badges de statut dans son code ; cp2 retient radius-sm [hypothèse] pour distinguer le tag de la pastille de statut.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : design#d4
  - Texte de la réponse : Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : le tag de frontmatter a un coin de 4 px (`radius-sm`) et la pastille de statut un coin en pilule (`radius-full`) `[observé]` (agf-studio-front:src/app/artifacts/artifact-page.component.css, `.tag` ; agf-studio-front:src/app/artifacts/status-badge.component.css, `.badge`)

Origine : design · answered · - · - · r1
- **q9** · 2026-10-20 · answered · Que dit le texte d'une pastille de statut : la valeur du statut telle que la méthode l'écrit (in-progress), ou un mot français (En cours) ? Le product owner parle de « actif, encore en cours » [déclaré], le product glossary donne active et in-progress en exemple [document], le glossaire de la méthode garde les statuts en anglais [document] et le design system veut un mot français toujours écrit [document] ; cp1 retient la valeur de la méthode [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : design#d5
  - Texte de la réponse : Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : le texte d'une pastille de statut est la valeur du statut telle que la méthode l'écrit (`in-progress`, `active`), mise en capitales par le style et non dans le texte, et le nom accessible de la pastille dit « Statut : » suivi de cette valeur `[observé]` (agf-studio-front:src/app/artifacts/status-badge.component.ts ; agf-studio-front:src/app/artifacts/status-badge.component.css, `text-transform: uppercase` ; agf-studio-front:src/app/artifacts/artifact-list.component.html, même valeur dans la liste)

Origine : design · answered · - · - · r1
- **q14** · 2026-10-20 · answered · Comment se rendent les éléments du markdown que le design system ne style pas : titres de niveau 3 et 4, citations, police des tables (sans small ou mono, que le design system dit des deux façons), blocs de code clairs, mesure de lecture du corps (content-max-w de 1200 px est trop large pour lire) ? cp9 rend ce que le design system couvre et laisse le reste sans style [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : design#d6
  - Texte de la réponse : Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : le corps d'un artefact se rend ainsi `[observé]` — le `h1` de la page est le titre de l'artefact, donc `#` du corps devient `h2`, `##` devient `h3`, jusqu'à `h6` (agf-studio-front:src/app/artifacts/markdown.ts) ; la mesure de lecture est de 72 caractères, `h2` a une marge haute de 24 px, un bloc de code est sur `surface` avec un filet `line` et `radius-md`, le code en ligne est en 14 px sur `surface`, une table a ses bordures `line` et un remplissage de 4 px sur 8 px, un lien est en `navy` (agf-studio-front:src/app/artifacts/artifact-page.component.css, `.body`) ; les titres de niveau 3 à 6, les citations et les listes gardent le style par défaut du navigateur, et le HTML brut du corps s'affiche comme du texte (agf-studio-front:src/app/artifacts/markdown.ts)

Origine : design · answered · 2026-10-23 · UX Designer · r1
- **q22** · 2026-10-21 · answered · Le product owner confirme-t-il les principes de design et la liste « vu partout » écrits le 2026-10-21 d'après son intention (design#d7) ? Les principes sont : le texte de l'artefact est l'interface, un seul élément fort par écran, un mouvement qui explique, une présence de l'agent visible et discrète, les mots du vault, un geste neuf qui porte la nouveauté ; la liste « vu partout » (tableaux denses en vue principale, cartes à ombre, barre latérale d'icônes, bouton principal bleu par défaut, pile de notifications, bulles de messagerie, roue de chargement au centre, fenêtre modale pour lire) vient de l'analyse de la coordination, pas du product owner, qui n'a nommé ni ce qu'il juge « vu partout » ni ce qui ferait la différence. Proposition : tout confirmer tel quel, et retirer ou ajouter ce que le product owner nomme [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : design#d9
  - Texte de la réponse : Réponse à design#q22 `[hypothèse]` : les six principes de design#d7 sont gardés tels qu'écrits, et la liste « vu partout » de « À faire, à éviter » reçoit ce que l'audit montre `[observé]` (src-009) : la police par défaut du navigateur et ses liens bleus soulignés ; une rangée de boutons tous identiques, sans groupe ni hiérarchie ; des comptes écrits en texte brut comme un journal ; la case à cocher bleue du navigateur ; une page blanche pour une route inconnue ; du markdown ou de la syntaxe de git à l'écran. Chaque ligne s'écrit « à faire » et « à éviter » dans la table.

Origine : design · answered · 2026-10-23 · UX Designer · r1
- **q19** · 2026-10-20 · answered · Le front garde-t-il Angular Material, thémé avec les tokens du design system, ou construit-il ses composants sur les classes du design system en gardant le CDK ? La copie du design system donne ses tokens en tableaux mais pas son fichier tokens.css : qui l'écrit et le tient à jour ? Le choix revient à l'Architect, qui l'enregistre en décision d'architecture ; l'analyse de la coordination recommande de garder le CDK et de réécrire les composants visibles [hypothèse].
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - Réponse : design#d10
  - Texte de la réponse : Réponse à design#q19 `[hypothèse]` : le front construit ses composants sur les classes et les tokens du design system « Agentic Factory », sans bibliothèque de composants ; le front n'a pas Angular Material dans ses dépendances `[observé]` (agf-studio-front:package.json), donc il n'y a rien à retirer, et l'Angular CDK reste réservé au comportement (overlay, accessibilité, défilement), comme adr-001 l'a décidé. Le fichier de tokens du front, `tokens.css`, est écrit par la construction à partir des tableaux de ce design et de src-005 : une variable CSS par token, au nom du design system précédé de `--` (`--ink`, `--surface`, `--space-md`, `--radius-md`, `--hairline`, `--text-h1`, `--font-display`), les noms de variables de src-005 (sections Type, Spacing, Radius) faisant foi ; aucune valeur de couleur, de taille, d'espacement ou de rayon n'est écrite hors de ce fichier.

Origine : design · answered · 2026-10-23 · UX Designer · r1
- **q18** · 2026-10-20 · answered · Comment le front obtient-il les polices Bricolage Grotesque et Hanken Grotesk, et quelle est leur licence ? La copie du design system ne contient aucun fichier de police et ne dit pas la licence de ces deux polices ; JetBrains Mono est déjà dans le code hérité sous licence OFL 1.1 [observé], et les trois familles doivent être servies par le produit sans chargement tiers.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - Réponse : design#d11
  - Texte de la réponse : Réponse à design#q18 `[hypothèse]` : le front sert lui-même, sans chargement tiers, trois fichiers de police variables au format woff2 pour les trois familles de src-005 (section Font files) : `BricolageGrotesque-Variable.woff2`, `HankenGrotesk-Variable.woff2` et `JetBrainsMono-Variable.woff2`, sous `public/fonts/` avec le fichier de licence de chaque police (adr-001), déclarés par des règles `@font-face` du fichier de tokens. Les trois polices sont sous licence SIL Open Font License 1.1 `[observé]` (fichiers OFL.txt lus le 2026-10-23 : Bricolage Grotesque, © 2022 The Bricolage Grotesque Project Authors, github.com/ateliertriay/bricolage ; Hanken Grotesk, © 2021 The Hanken Grotesk Project Authors, github.com/marcologous/hanken-grotesk ; JetBrains Mono, © 2020 The JetBrains Mono Project Authors, github.com/JetBrains/JetBrainsMono) ; la licence autorise l'usage et la redistribution de la police avec une application, à condition de garder la notice et la licence avec les fichiers.

Origine : design · corrected · 2026-10-29 · UX Designer · r1
- **q26** · 2026-10-29 · open · Quelle composition visuelle pour les trois zones, l’arbre cp31, les onglets cp32, la recherche cp33 et l’accès de réouverture du chat cp34 ? Définir leurs largeurs, contrôles et états avec les tokens existants, sans réintroduire un fichier lu déconnecté du sujet du chat. Préciser aussi la place du graphe local, de l’historique et de la relecture ; design#q15 et design#q16 restent pertinents.
  - Posée par : UX Designer
  - Responsable : UX Designer
  - Bloquante : non

Origine : design · answered · 2026-10-29 · UX designer · r1
- **q27** · 2026-10-29 · answered · Quel visualiseur Git existant réutiliser pour sc-014 et cp35, en mode unifié ou côte à côte, avec quels états accessibles et quel traitement visuel des ajouts et suppressions ? Préciser le retour à la lecture et la navigation entre fichiers sans inventer un format de proposition. L’extension éventuelle de ce rendu à sc-006 demande une réconciliation avec req-025.
  - Posée par : UX Designer
  - Responsable : UX Designer et Architect
  - Bloquante : non
  - Réponse partielle : design#d16
  - Réponse : design#d18
  - Texte de la réponse : cp35 emploie diff2html 3.4.56 core unifié selon adr-017, avec fichiers et commandes natifs accessibles. Les ajouts sont marqués + et un fond navy-tint ; les retraits sont marqués − et un texte barré sur surface, sans couleur signifiant un jugement métier. Le patch original reste accessible. Retour à la lecture et navigation de fichiers selon sc-014 ; aucune extension à sc-006.

Origine : design · answered · 2026-10-29 · UX designer · r2
- **q16** · 2026-10-20 · answered · Quelle largeur pour le panneau latéral de la page d'un artefact (liens et graphe local), peut-il se replier, et que devient-il quand la fenêtre est étroite ? Le design system ne donne que son fond, son filet et son rayon (cp4).
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : design#d20
  - Texte de la réponse : [déclaré] Les liens sortants et entrants et le graphe local de sc-005 rejoignent la navigation gauche existante, dans « Liens de cet artefact », repliable, identifié par le titre et la clé de l’artefact courant. Les listes précèdent le graphe. Arbre, recherche, Méthode, Product Knowledge et Product Delivery restent accessibles ; aucune quatrième colonne ni panneau de liens à droite. Changer d’onglet actualise ce contexte sans changer celui de la conversation ; masquer la lecture conserve sa dernière cible, et un espace sans artefact courant ne montre pas les liens d’un autre artefact. Sur grand écran, le corps bénéficie de toute la largeur ainsi libérée. À 700 px et moins, la commande de navigation existante montre la navigation gauche et son contexte ; sélectionner un artefact revient au lecteur. Navigation et lecture restent toutes deux accessibles par cette commande, avec focus utilisable. Entre 701 et 800 px, la navigation reste présente et le lecteur garde ses espacements compacts. Cette adaptation ne vaut que pour la composition lecture/navigation demandée : elle remplace ici l’ancienne exclusion sous 1280 px, sans promettre une refonte mobile générale. Le corps Markdown utilise la largeur disponible dans le panneau central, sans réserve latérale pour les liens ou le graphe et sans plafond de 72 caractères. Le lecteur a un remplissage intérieur `gutter` (24 px) au-delà de 800 px et `space-md` (16 px) à 800 px et moins, sur ses quatre côtés ; ces tokens existent déjà. La table source conserve ses identifiants entiers, par exemple cp1 ; si elle dépasse la largeur disponible, son défilement horizontal reste local et accessible au clavier.
