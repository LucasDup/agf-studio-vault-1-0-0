---
id: ftr-010
type: feature
title: Une interface au design de la factory, de l'accueil au diff
status: ready
template_version: 6
slice: null
kpis: []
depends_on:
  - ftr-003
  - ftr-005
---

# ftr-010 · Une interface au design de la factory, de l'accueil au diff

## Pourquoi

Le product owner juge l'interface construite « horrible » `[déclaré]` (product owner d'agf-studio, 2026-10-23, `src-009`).
L'audit du même jour mesure l'écart : le vault contient un design complet (`design`, `src-005`) et le front n'en applique qu'environ 5 % : aucune feuille de style globale, aucune police du design, une pastille de statut écrite deux fois, aucun bandeau, une liste de 308 lignes sur 21 934 px `[observé]` (`src-009`).
Les product owners et les business analysts de l'équipe lisent chaque jour cet écran ; `ftr-005` et `ftr-006` ajoutent des écrans maintenant, et ils s'écriraient dans le même aspect brut si le système n'est pas chargé avant eux.

## Résultat attendu

Un product owner ouvre son espace et reconnaît le design de la factory sur chaque écran existant, de l'aperçu à la comparaison de deux versions, sans rien lire d'autre que le texte des artefacts : une démonstration de ces écrans, à 1440 px, montre les trois polices, le bandeau de l'espace, la pastille unique et les états dessinés ; la preuve est cette démonstration, acceptée par le product owner.

## Périmètre

**Dans le périmètre**

- Les tokens et les trois polices du design sur tous les écrans construits, le titre de chaque écran et le focus (`cap-interface`, `req-068`).
- Le bandeau commun de l'espace et le contenu centré (`req-069`).
- La pastille de statut unique et le message d'état avec son squelette de chargement, y compris l'adresse inconnue (`req-070`, `req-071`).
- L'aperçu en chiffres avec le statut choisi par sa pastille, et la liste des artefacts en groupes repliables par type (`req-072`, `req-073`).
- La page d'un artefact en colonne avec son panneau de liens, et les différences entre deux versions lues comme du texte rendu (`req-074`, `req-075`).

**Hors périmètre**

- L'écran de choix du vault : `req-028#ac2` l'a déjà retiré de la tranche locale et `ftr-005` le livre ; cette feature ne le refait pas.
- Les écrans qui ne sont pas construits (graphe, journal des décisions, conversation, connexion) : ils adoptent le bandeau et les tokens quand `ftr-006` et les autres features les construisent.
- Un écran étroit : la largeur minimale reste 1280 px (`experience#d6`) ; le mode sombre aussi (`design#q17`).
- Le contenu et le comportement des écrans, déjà décrits : `req-015` à `req-021`, `req-024`, `req-025`, `req-030`, et les dates de la frise en JJ/MM/AAAA, `req-064`.

**Contraintes**

- Les composants s'écrivent avec les classes et les tokens du design system « Agentic Factory », sans bibliothèque de composants ; les polices sont servies par l'application (`design#d10`, `design#d11`, `adr-025`).
- Les identifiants de test des écrans déjà livrés ne changent pas : un nouvel élément prend une nouvelle ligne (`sc-003`).
- Accessibilité et ouverture d'une page : `req-038`, `req-037`.
- Les critères de `req-015`, `req-016` et `req-030` qui lisent une ligne de la liste s'entendent sur les lignes d'un groupe ouvert (`ftr-010#d1`).

## Évolutions de contrat

Aucune.

## Terminé quand

1. Chaque écran construit s'affiche en Hanken Grotesk, Bricolage Grotesque et JetBrains Mono servies par l'application, et aucune feuille de style de composant ne porte de couleur écrite en hexadécimal (`req-068#ac1 « Les trois polices, servies par l'application »`, `req-068#ac3 « Aucune valeur en dur hors du fichier de tokens »`).
2. Chaque écran de l'espace s'ouvre sous un bandeau qui montre le logotype, le nom de l'espace et les écrans de l'espace, dans un contenu centré de 1200 px au plus, sans rechargement d'un écran à l'autre (`req-069#ac1 « Le bandeau »`, `req-069#ac3 « Un contenu centré et borné »`, `req-069#ac4 « Le bandeau reste en place d'un écran à l'autre »`).
3. Un statut a la même pastille, avec son mot et sa marque, dans l'aperçu, la liste, les liens et la comparaison de deux versions (`req-070#ac1 « La même pastille partout »`, `req-070#ac4 « Un seul composant »`).
4. Un chargement montre des blocs aux dimensions du contenu, un artefact introuvable un message avec sa sortie, et une adresse inconnue n'est plus une page blanche (`req-071#ac1 « Le chargement montre une forme »`, `req-071#ac3 « Un artefact introuvable »`, `req-071#ac4 « Une adresse inconnue »`).
5. L'aperçu ouvre sur trois tuiles pleine largeur, le statut se choisit par sa pastille, et la liste d'un espace de 308 artefacts montre 18 groupes repliés au lieu de 308 lignes (`req-072#ac1 « Les trois tuiles ouvrent l'écran »`, `req-072#ac3 « Le statut se choisit par sa pastille »`, `req-073#ac1 « Les groupes sont repliés à l'ouverture »`).
6. La page d'un artefact montre son titre une fois, ses critères gherkin lisibles en entier et son panneau de liens à côté, et les différences entre deux versions se lisent sous « Changements entre le… et le… », sans syntaxe (`req-074#ac1 « Le titre n'apparaît qu'une fois »`, `req-074#ac5 « Les blocs de code se lisent en entier »`, `req-075#ac1 « La phrase qui date les changements »`, `req-075#ac2 « Du texte rendu, sans syntaxe »`).

## Hypothèses

- Les décisions de design `design#d8` à `design#d13` et la décision `experience#d18` (liste groupée par type) sont celles de l'UX Designer par délégation du product owner, qui les confirme ou les corrige `[hypothèse]`.
- Les écrans de `ftr-006` adoptent le bandeau et les tokens à leur construction, sans story de cette feature `[hypothèse]`.

## Décisions

- **d1** · 2026-10-23 · Les critères de req-015, req-016 et req-030 qui lisent une ligne de la liste (req-015#ac1, ac2, ac4 ; req-016#ac1 ; req-030#ac2) s'entendent, depuis cette feature, sur les lignes d'un groupe ouvert : un test d'acceptation ouvre d'abord le groupe du type, puis lit la ligne ; ces requirements restent `active` et inchangés, et les identifiants de test de sc-003 ne changent pas (design#cp30, experience#d18) [hypothèse].
  - Raison : La revue cas limites a relevé que les groupes repliés (req-073#ac1) contredisent à la lettre ces critères, qui attendent des lignes visibles à l'ouverture. Corriger un requirement `active` autrement qu'en place passerait par un nouveau requirement qui le remplace, ce qui rouvre des critères prouvés pour un changement de présentation. Ce qui renverserait cette décision : le product owner veut la liste à plat, ou l'analyste juge qu'un test doit rester vert sans geste (alors req-015 et req-016 sont remplacés).
  - Alternatives écartées : Remplacer req-015, req-016 et req-030 : écarté, leurs critères de comportement ne changent pas. Garder la liste dépliée : écarté, 22 000 px (src-009).
  - Décidé par : PM
- **d2** · 2026-10-23 · Indications pour le découpage, sans valeur de stories [hypothèse] : l'ordre de l'audit, d'abord les tokens et les polices (req-068), puis le bandeau (req-069), la pastille (req-070) et les états (req-071), puis un écran à la fois, l'aperçu et la liste (req-072, req-073), la page d'un artefact (req-074), les différences (req-075). Le rendu des différences en texte rendu (req-075#ac2, ac3) dépend de la forme des segments au mot que renvoie le contrat artifact-diff, qui peuvent couper un « ** » ou une clôture : l'analyste de la factory en fait un spike ou une hypothèse de story ; si le front ne peut pas, le back doit envoyer des limites de bloc, ce qui est un changement de contrat à écrire alors. Les écrans de ftr-006 adoptent le bandeau et les tokens à leur construction.
  - Raison : Ordre et risque donnés par l'audit (src-009) et la revue de l'architecte ; le découpage en stories est le travail de l'analyste de la factory.
  - Décidé par : PM
- **d3** · 2026-10-23 · Revue cas limites (lentille edge-case-hunter, sous-session à contexte vierge) de la feature et de req-068 à req-075 : verdict passable. Dimensions : critères décidables correcte ; cohérence avec l'existant mince ; cas limites mince ; citations des « terminé quand » solide ; périmètres correcte ; la feature cite plutôt qu'elle ne reformule correcte. Constat élevé : les groupes repliés contredisent des critères actifs de req-015, req-016 et req-030 (corrigé par ftr-010#d1 et la contrainte de la feature). Constats moyens corrigés dans les critères : req-071#ac5 contredisait ac3 et ac4 (reformulé en structure commune), la lecture en échec manquait (req-071#ac6), l'ID d'une adresse inconnue (req-071#ac3), l'espace sans artefact (req-072#ac5), le statut de tous les types (req-072#ac3), l'ordre des dates (req-075#ac1), le passage suivant en « ou » (req-075#ac4), le nom de l'espace du bandeau (req-069#ac1), l'assainissement du texte rendu (req-075#ac2) ; req-068#ac3, req-070#ac4 et req-071#ac5 décrivaient du code et sont réécrits en démonstration à l'écran. Constats reportés au découpage ou ignorés : statut absent ou illisible et familles « Prêt » et « Actif » sans exemple (req-070), corps sans titre ou artefact sans ID (req-074#ac1, ac2), panneau fixe plus haut que la fenêtre (req-074#ac4), changements d'un bloc entier ou de syntaxe seule et passage marqué sans la couleur seule (req-075#ac3), conservation du choix de statut et clavier des pastilles (req-072), mesure à 1280 px, repli de police, singulier et ID absent d'une ligne (req-073#ac3), gabarit du titre d'onglet (req-068#ac4). Le chevauchement de req-075#ac5 avec req-024 et req-064 est assumé : il ne vise que le design de la frise.
  - Raison : Gate de la feature : la lentille edge-case-hunter doit avoir tourné avant validated ; la relecture est faite par une session distincte de celle qui a écrit les artefacts. Aucun constat critique ; le constat élevé est traité, les constats moyens qui changeaient un critère sont corrigés, les autres sont des lacunes de cas que l'analyste de la factory couvre en écrivant les stories.
  - Décidé par : reviewer
- **d4** · 2026-10-23 · Revue de l'architecte sur ftr-010 (relecture de conformité par une session à contexte vierge, 2026-10-23) : verdict bon. « Évolutions de contrat : Aucune. » est vrai : la liste groupée, le choix du statut, les différences, la route inconnue et la page d'un artefact se lisent dans les contrats artifact-list, vault-overview, artifact-diff, artifact-history et artifact déjà écrits ; aucune contradiction avec adr-025 (tokens, polices sous public/fonts, pas de bibliothèque de composants, CDK au comportement) ni avec design#d10 et design#d11 ; aucune nouvelle décision d'architecture. Constats moyens : le trigramme du bandeau n'a pas de source livrée (corrigé : le nom de l'espace de la route, req-069#ac1) ; le rendu du texte avec marques dépend des segments au mot (reporté au découpage, ftr-010#d2). Constats faibles : assainissement du texte rendu (ajouté à req-075#ac2) ; architecture#q20 sur les licences est à fermer par l'Architect, la licence étant lue dans design#d11 ; adr-025 est cité par req-068 seul.
  - Raison : Ligne de porte « l'architecte l'a aussi relue » : la feature ou un requirement qui la nomme cite un adr (req-068, adr-025). Ce n'est pas une décision de l'Architect de l'équipe : c'est une relecture de conformité demandée par le coordinateur, à confirmer par l'Architect quand il ferme architecture#q20.
  - Décidé par : reviewer
- **d5** · 2026-10-23 · Passage au statut validated confirmé : La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions. ; L'Architect a aussi relu la feature, parce qu'elle touche l'architecture (elle change un contrat, ou elle ou un requirement qui la nomme cite un adr).
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d6** · 2026-10-22 · Découpage en 8 stories de comportement, toutes dans agf-studio-front, sans story de contrat (aucune évolution de contrat) ni story d'initialisation (clone du front absent, une question ouverte sur sty-065). Ordre : sty-065 (tokens, polices, titre d'onglet, focus : balle traçante et socle), puis en parallèle sty-066 (bandeau) et sty-067 (pastille), puis sty-068 (états), sty-069 (aperçu), sty-070 (liste groupée), sty-071 (page d'un artefact), sty-072 (différences). Aucun périmètre différé. Le rendu des différences sur les segments au mot (ftr-010#d2) est une hypothèse de sty-072 portée par une question ouverte non bloquante à l'architecte, sans spike. [hypothèse]
  - Raison : Ordre de l'audit src-009 repris de ftr-010#d2 ; un écran par story, chaque requirement de ftr-010 couvert par une story, tous les critères cités.
  - Décidé par : exécution headless
- **d8** · 2026-10-22 · The breakdown workflow has cut the feature's stories.
  - Raison : Huit stories sty-065 à sty-072 découpées (ftr-010#d6), couverture des critères vérifiée par transition.py ; le découpage existe, la revue relève seulement l'ordre de sty-067.
  - Décidé par : reviewer
_2 décisions remplacées, voir l'historique._

- **d10** · 2026-10-22 · Verdict : acceptée. Acceptation de ftr-010 et de ses huit stories sty-065 à sty-072 pour le build, avec les tests d'acceptation agf-studio-acceptance@693982f274575be76b84c4638b4b46efe35b38a2. Verdict global : bon. Dimensions : valeur et résultat attendu solide ; couverture des critères solide ; découpage correcte ; cas limites mince ; évolutions de contrat sans objet (Aucune., confirmé par ftr-010#d4). Décisions revues depuis validated : ftr-010#d6 (découpage), ftr-010#d8 (stories coupées), ftr-010#d9 (seconde revue, bon), sty-067#d3 et sty-069#d2 (req-070#ac1 et ac4 passent à sty-069), et q1 (devops, non bloquante).
  - Raison : transition.py vérifie la couverture : chaque critère de req-068 à req-075 est cité par une story. La seconde revue (ftr-010#d9) rend bon, sans constat critique ni élevé ; aucune question bloquante (sty-065#q1, sty-072#q1, ftr-010#q1 non bloquantes). Constats moyens acceptés avec risque, à suivre au build : les cas reportés par ftr-010#d3 (statut absent, clavier et conservation du choix des pastilles, corps sans titre, panneau plus haut que la fenêtre, passage ajouté marqué par la seule couleur) ne sont vérifiés par aucune story, Correction : les reprendre en bugs ou en story de suite si la démonstration les montre ; les scénarios existants de req-015#ac1, ac2, ac4, req-016#ac1, req-030#ac2 et req-070#ac1 doivent ouvrir le groupe du type une fois sty-070 livrée (ftr-010#d1), Correction : le testeur les tient à jour dans le dépôt d'acceptation ; la faisabilité du rendu sur les segments au mot (sty-072#q1) reste une hypothèse, Correction : un repli serait une évolution de contrat qui renvoie la feature en conception. Constat faible : le squelette de sty-068 suit les tuiles et les lignes d'avant sty-069 et sty-070. La valeur pour le product owner (le design reconnu sur chaque écran construit) est portée de bout en bout par les huit stories.
  - Décidé par : product
  - Verdict : acceptée
  - Tests d'acceptation : agf-studio-acceptance@693982f274575be76b84c4638b4b46efe35b38a2
- **d11** · 2026-10-23 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par product
  - Décidé par : product
- **d12** · 2026-10-23 · Troisième revue du design de ftr-010 et de ses stories sty-065 à sty-072, après sty-065#d3, sty-072#d3 et l'acceptation ftr-010#d10 (lentille adversarial, angles développeur, UX Designer, Product Manager, architecte) : Verdict global : bon. Dimensions : développeur correcte ; UX correcte ; Product Manager correcte ; architecte correcte ; découpage mince. Aucun constat critique ni élevé. Constats moyens toujours ouverts, acceptés avec risque par ftr-010#d10 : les cas reportés au découpage par ftr-010#d3 (statut absent, clavier et conservation du choix des pastilles, corps sans titre, panneau plus haut que la fenêtre, passage ajouté marqué par la seule couleur) ne sont vérifiés par aucune story alors que ftr-010#d6 dit « aucun périmètre différé » ; ftr-010#d1 ne couvre toujours pas req-070#ac1, dont le scénario lit une ligne de la liste que sty-070 replie, et ni sty-069 ni sty-070 ne le disent dans leurs limites ; le rendu sur les segments au mot reste une hypothèse sans spike (sty-072#d3), dont le repli serait une évolution du contrat artifact-diff qui renvoie la feature en conception. Constats faibles : l'état du front n'est pas lu, gardé en hypothèse vérifiée par le builder (sty-065#d3) ; le squelette de sty-068 suit les tuiles et les lignes d'avant sty-069 et sty-070. Aucun constat corrigé par cette revue : ils restent à l'analyste et au product manager.
  - Raison : Revue de spécification de la factory sur la feature prête ; une seule dimension mince et aucun constat critique donnent bon (findings.md). Les décisions ajoutées depuis ftr-010#d9 tranchent sty-065#q1 et sty-072#q1 en hypothèses étiquetées, sans changer de critère.
  - Remplace : ftr-010#d9
  - Décidé par : reviewer

## Questions ouvertes

- **q1** · 2026-10-23 · open · l'étape devops n'a rien changé ; constat du testeur : DEVOPS: pas de besoin nouveau pour ce passage.
  - Posée par : exécution headless
  - Responsable : devops
  - Bloquante : non
- **q3** · 2026-10-23 · open · req-068#ac2 est à clarifier : req-068#ac2 : to-clarify, its scenario finds the status badge by the data-testid status-badge, which no screen declares in testids.json; use a declared testid or an accessible locator, or have the testid declared on the screen
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q4** · 2026-10-23 · open · req-068#ac5 est à clarifier : req-068#ac5 : to-clarify, the pressed-button scenario finds the type row by the data-testid vault-home-type-row, which no screen declares in testids.json; use a declared testid (vault-home-type-status-count) or an accessible locator, or have the testid declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q5** · 2026-10-23 · open · req-069#ac1 est à clarifier : req-069#ac1 : to-clarify, its scenario finds the banner, logo and space name by the data-testids shell-banner, shell-banner-logo and shell-banner-space, which no screen declares in testids.json; use an accessible locator (banner landmark) or have the testids declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q6** · 2026-10-23 · open · req-069#ac2 est à clarifier : req-069#ac2 : to-clarify, its scenario finds the banner by the data-testid shell-banner, which no screen declares in testids.json; use an accessible locator (banner landmark, aria-current) or have the testid declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q7** · 2026-10-23 · open · req-069#ac4 est à clarifier : req-069#ac4 : to-clarify, its scenario finds the banner by the data-testid shell-banner, which no screen declares in testids.json; use an accessible locator or have the testid declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q8** · 2026-10-23 · open · req-070#ac2 est à clarifier : req-070#ac2 : to-clarify, its scenario finds the badge by the data-testid status-badge, which no screen declares in testids.json; use a declared badge testid (artifact-page-status-badge) or have the testid declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q9** · 2026-10-23 · open · req-070#ac3 est à clarifier : req-070#ac3 : to-clarify, its scenario finds the badge by the data-testid status-badge, which no screen declares in testids.json; use a declared badge testid (artifact-page-status-badge) or have the testid declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q10** · 2026-10-23 · open · req-071#ac1 est à clarifier : req-071#ac1 : to-clarify, its scenario finds the skeleton by the data-testids loading-skeleton and loading-skeleton-block, which no screen declares in testids.json; use an accessible locator (aria-busy) or have the testids declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q11** · 2026-10-23 · open · req-071#ac2 est à clarifier : req-071#ac2 : to-clarify, its scenario relies on the data-testids loading-skeleton and shell-banner, which no screen declares in testids.json; use accessible locators or have the testids declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q12** · 2026-10-23 · open · req-071#ac3 est à clarifier : req-071#ac3 : to-clarify, its scenario finds the state message by the data-testids state-message, state-message-title, state-message-text and state-message-exit, which no screen declares in testids.json; use a declared testid (artifact-page-not-found-message) or have the testids declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q13** · 2026-10-23 · open · req-071#ac4 est à clarifier : req-071#ac4 : to-clarify, its scenario finds the state message by the data-testids state-message and state-message-exit, which no screen declares in testids.json; use an accessible locator or have the testids declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q14** · 2026-10-23 · open · req-071#ac5 est à clarifier : req-071#ac5 : to-clarify, its scenario relies on the data-testids state-message, loading-skeleton and shell-banner, which no screen declares in testids.json; use accessible locators or have the testids declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q15** · 2026-10-23 · open · req-071#ac6 est à clarifier : req-071#ac6 : to-clarify, its scenarios rely on the data-testids state-message, state-message-exit, loading-skeleton and shell-banner, which no screen declares in testids.json; use accessible locators or have the testids declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q16** · 2026-10-23 · open · req-072#ac2 est à clarifier : req-072#ac2 : to-clarify, its scenario finds the type row and name by the data-testids vault-home-type-row and vault-home-type-name, which no screen declares in testids.json; use the declared vault-home-type-status-count or have the testids declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q17** · 2026-10-23 · open · req-072#ac3 est à clarifier : req-072#ac3 : to-clarify, its scenario finds the type row by the data-testid vault-home-type-row, which no screen declares in testids.json; use the declared vault-home-type-status-count or have the testid declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q18** · 2026-10-23 · open · req-072#ac4 est à clarifier : req-072#ac4 : to-clarify, its scenario finds the type row by the data-testid vault-home-type-row, which no screen declares in testids.json; use the declared vault-home-type-status-count or have the testid declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q19** · 2026-10-23 · open · req-070#ac1 est à clarifier : req-070#ac1 : to-clarify, its scenario relies on the data-testids status-badge and vault-home-type-row, which no screen declares in testids.json; use the declared badge testids of each screen or have the testids declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q20** · 2026-10-23 · open · req-070#ac4 est à clarifier : req-070#ac4 : to-clarify, its scenario relies on the data-testids status-badge and vault-home-type-row, which no screen declares in testids.json; use the declared badge testids of each screen or have the testids declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q21** · 2026-10-23 · open · req-073#ac3 est à clarifier : req-073#ac3 : to-clarify, its scenario finds the row ID by the data-testid artifact-list-row-id, which no screen declares in testids.json; read the ID inside the declared artifact-list-row or have the testid declared on sc-003
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q22** · 2026-10-23 · open · req-073#ac5 est à clarifier : req-073#ac5 : to-clarify, its scenario finds the type row by the data-testid vault-home-type-row, which no screen declares in testids.json; use the declared vault-home-type-status-count or have the testid declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q23** · 2026-10-23 · open · req-074#ac1 est à clarifier : req-074#ac1 : to-clarify, its scenario finds the marker line by the data-testid artifact-page-meta, which no screen declares in testids.json; use declared sc-004 testids or have the testid declared on sc-004
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q24** · 2026-10-23 · open · req-074#ac2 est à clarifier : req-074#ac2 : to-clarify, its scenario relies on the data-testids artifact-page-meta and status-badge, which no screen declares in testids.json; use declared sc-004 testids (artifact-page-tag, artifact-page-status-badge, artifact-page-source-path) or have them declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q25** · 2026-10-23 · open · req-074#ac3 est à clarifier : req-074#ac3 : to-clarify, its scenario finds the links panel by the data-testid artifact-links-panel, which no screen declares in testids.json; use the declared artifact-links-outgoing/incoming containers or have the testid declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q26** · 2026-10-23 · open · req-074#ac4 est à clarifier : req-074#ac4 : to-clarify, its scenario finds the links panel by the data-testid artifact-links-panel, which no screen declares in testids.json; use the declared artifact-links-outgoing/incoming containers or have the testid declared
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q27** · 2026-10-23 · open · req-075#ac1 est à clarifier : req-075#ac1 : to-clarify, its scenario finds the heading by the data-testid artifact-history-diff-heading, which no screen declares in testids.json; locate the h2 above the declared artifact-history-diff or have the testid declared on sc-006
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q28** · 2026-10-23 · open · req-075#ac4 est à clarifier : req-075#ac4 : to-clarify, its scenarios find the next-passage control by the data-testid artifact-history-diff-next, which no screen declares in testids.json; use an accessible locator (button named Passage suivant) or have the testid declared on sc-006
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
