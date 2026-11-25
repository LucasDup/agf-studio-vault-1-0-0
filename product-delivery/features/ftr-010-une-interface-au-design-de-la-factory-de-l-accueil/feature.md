---
id: ftr-010
type: feature
title: Une interface au design de la factory, de l'accueil au diff
status: done
template_version: 8
slice: null
budget_days: null
opportunity: null
outcomes: []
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

## Solution

**Dans le périmètre**

- Les tokens et les trois polices du design sur tous les écrans construits, le titre de chaque écran et le focus (`cap-interface`, `req-068`).
- Le bandeau commun de l'espace et le contenu centré (`req-069`).
- La pastille de statut unique et le message d'état avec son squelette de chargement, y compris l'adresse inconnue (`req-070`, `req-071`).
- L'aperçu en chiffres avec le statut choisi par sa pastille, et la liste des artefacts en groupes repliables par type (`req-072`, `req-073`).
- La page d'un artefact en colonne avec son panneau de liens, et les différences entre deux versions lues comme du texte rendu (`req-074`, `req-075`).

**Exclu**

- L'écran de choix du vault : `req-028#ac2` l'a déjà retiré de la tranche locale et `ftr-005` le livre ; cette feature ne le refait pas.
- Les écrans qui ne sont pas construits (graphe, journal des décisions, conversation, connexion) : ils adoptent le bandeau et les tokens quand `ftr-006` et les autres features les construisent.
- Un écran étroit : la largeur minimale reste 1280 px (`experience#d6`) ; le mode sombre aussi (`design#q17`).
- Le contenu et le comportement des écrans, déjà décrits : `req-015` à `req-021`, `req-024`, `req-025`, `req-030`, et les dates de la frise en JJ/MM/AAAA, `req-064`.

**Contraintes et pièges**

- Les composants s'écrivent avec les classes et les tokens du design system « Agentic Factory », sans bibliothèque de composants ; les polices sont servies par l'application (`design#d10`, `design#d11`, `adr-001`).
- Les identifiants de test des écrans déjà livrés ne changent pas : un nouvel élément prend une nouvelle ligne (`sc-003`).
- Accessibilité et ouverture d'une page : `req-038`, `req-037`.
- Les critères de `req-015`, `req-016` et `req-030` qui lisent une ligne de la liste s'entendent sur les lignes d'un groupe ouvert (`ftr-010#d1`).

## Évolutions d'interface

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
- **d4** · 2026-10-23 · Revue de l'architecte sur ftr-010 (relecture de conformité par une session à contexte vierge, 2026-10-23) : verdict bon. « Évolutions de contrat : Aucune. » est vrai : la liste groupée, le choix du statut, les différences, la route inconnue et la page d'un artefact se lisent dans les contrats artifact-list, vault-overview, artifact-diff, artifact-history et artifact déjà écrits ; aucune contradiction avec adr-001 (tokens, polices sous public/fonts, pas de bibliothèque de composants, CDK au comportement) ni avec design#d10 et design#d11 ; aucune nouvelle décision d'architecture. Constats moyens : le trigramme du bandeau n'a pas de source livrée (corrigé : le nom de l'espace de la route, req-069#ac1) ; le rendu du texte avec marques dépend des segments au mot (reporté au découpage, ftr-010#d2). Constats faibles : assainissement du texte rendu (ajouté à req-075#ac2) ; architecture#q20 sur les licences est à fermer par l'Architect, la licence étant lue dans design#d11 ; adr-001 est cité par req-068 seul.
  - Raison : Ligne de porte « l'architecte l'a aussi relue » : la feature ou un requirement qui la nomme cite un adr (req-068, adr-001). Ce n'est pas une décision de l'Architect de l'équipe : c'est une relecture de conformité demandée par le coordinateur, à confirmer par l'Architect quand il ferme architecture#q20.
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
_5 décisions remplacées, voir l'historique._

- **d11** · 2026-10-23 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par product
  - Décidé par : product
- **d13** · 2026-10-23 · Les identifiants de test que le juge de test trouvait absents du catalogue sont déclarés. Sur sc-017 (coque commune, composants partagés) : `shell-banner`, `shell-banner-logo`, `shell-banner-space`, `status-badge`, `state-message`, `state-message-title`, `state-message-text`, `state-message-exit`, `loading-skeleton`, `loading-skeleton-block`. Sur sc-002 : `vault-home-type-row`, `vault-home-type-name`. Sur sc-003 : `artifact-list-row-id`. Sur sc-004 : `artifact-page-meta`. Sur sc-005 : `artifact-links-panel`. Sur sc-006 : `artifact-history-diff-heading`, `artifact-history-diff-next`. Les identifiants déjà déclarés (`artifact-page-status-badge`, `vault-home-type-status-count`, `artifact-page-not-found-message`, `artifact-links-outgoing`, `artifact-links-incoming`, `artifact-list-row`) restent, sur l'élément qui entoure le composant partagé.
  - Raison : Les questions q3 à q28 de ftr-010, ouvertes par le juge de test, demandaient soit un repère accessible dans le scénario, soit l'identifiant déclaré sur l'écran. Le catalogue refuse le même identifiant sur deux écrans (links.py testids, gate des écrans) : les éléments communs sont donc déclarés une seule fois sur sc-017 (sc-017#d1), les autres sur leur écran (sc-002#d2, sc-003#d2, sc-004#d1, sc-005#d2, sc-006#d2). links.py testids rend problems: []. Les scénarios du testeur gardent les noms qu'ils emploient déjà. Décision prise par le coordinateur par délégation du product owner ; les questions sont à lui, non bloquantes.
  - Décidé par : coordinateur
- **d14** · 2026-10-23 · Quatrième revue du design de ftr-010, après les identifiants de test déclarés (ftr-010#d13, sc-017#d1, sc-002#d2, sc-003#d2, sc-004#d1, sc-005#d2, sc-006#d2), lentille adversarial, angles développeur, UX Designer, Product Manager, architecte : Verdict global : bon. Dimensions : développeur correcte ; UX correcte ; Product Manager correcte ; architecte correcte ; découpage mince. Aucun constat critique ni élevé. links.py testids rend problems: [] et chaque identifiant cité par d13 est au catalogue. Constats moyens nouveaux : sc-003#st1 dit encore « Message d'état « Chargement… » à la place du contenu » pour sc-003 et sc-005 à sc-009, alors que sc-017#st1 et req-071#ac1 demandent le squelette design#cp29, Correction : l'UX Designer remplace sc-003#st1 par un renvoi à sc-017#st1 ; aucune story de ftr-010 ne cite sc-017 ni les écrans qui portent les nouveaux identifiants (sty-066, sty-067, sty-068 ne citent que sc-003 dans leurs limites), si bien que le builder ne lit nulle part que shell-banner, status-badge, state-message et loading-skeleton doivent être posés, Correction : l'analyste ajoute sc-017 et l'écran concerné aux références de sty-066 à sty-072. Constats moyens toujours ouverts, acceptés avec risque par ftr-010#d10 : les cas reportés par ftr-010#d3 sans story, req-070#ac1 non couvert par ftr-010#d1, le rendu sur les segments au mot sans spike (sty-072#d3). Constats faibles : la règle de sc-017 « l'écran garde son identifiant sur l'élément qui entoure » vaut aussi pour artifact-list-row-status, artifact-links-item-status et artifact-history-diff-status-badge, que d13 ne nomme pas ; sc-017 n'est pas un écran atteignable mais un catalogue de composants, rangé comme écran pour l'unicité des identifiants. Aucun constat corrigé par cette revue : ils restent à l'UX Designer et à l'analyste.
  - Raison : Revue de spécification de la factory sur la feature prête après l'ajout des identifiants de test ; une seule dimension mince et aucun constat critique ni élevé donnent bon (findings.md). Les changements depuis ftr-010#d12 ne touchent aucun critère ni aucune story.
  - Remplace : ftr-010#d12
  - Décidé par : reviewer
- **d16** · 2026-10-23 · Verdict : acceptée. Acceptation de ftr-010 et de ses huit stories sty-065 à sty-072, en cours de build, avec les tests d'acceptation agf-studio-acceptance@49471838c4ef657e4a80d03541c08b0fb5b97418. Verdict global : bon. Dimensions : valeur et résultat attendu solide ; couverture des critères solide ; découpage correcte ; cas limites mince ; évolutions de contrat sans objet (Aucune., confirmé par ftr-010#d4). Décisions revues depuis le verdict précédent ftr-010#d15 : sty-065#d6 (corrections de scénarios du testeur gardées, TC-sty-065-01 remplacé par TC-sty-065-10, deux hypothèses de localisation acceptées), sty-066#d5 et sty-066#d6 (étapes de TC-sty-066-01 corrigées dans le dépôt d'acceptation, commit replacé avec ses trailers), sty-072#d6 et sty-072#d7 (blocages d'infrastructure, disque plein et réseau Docker résiduel, sans effet sur la story), les revues de code et les passages à done de sty-065 à sty-071 ; le périmètre du build est gelé.
  - Raison : Aucune décision depuis ftr-010#d15 ne change un critère, le périmètre ni une story : les changements portent sur les scénarios et les étapes du dépôt d'acceptation (le nouveau commit), où le critère prévaut et aucun test n'est affaibli (sty-066#d5 garde la comparaison de couleur), et sur l'infrastructure de la factory. Sept stories sur huit sont done, req-068 à req-074 actifs. Constats moyens acceptés avec risque, à suivre au build : les deux hypothèses de sty-065#d6 (ID lu dans la ligne de la liste, bouton pressé cherché dans toute la page) restent des localisations à confirmer ; le rendu sur les segments au mot reste une hypothèse sans spike (sty-072#d3), dont le repli serait une évolution du contrat artifact-diff qui renvoie la feature en conception ; les cas reportés par ftr-010#d3 sans story et req-070#ac1 hors de ftr-010#d1 restent acceptés avec risque comme dans ftr-010#d15 ; sc-003#st1 et les références des stories à sc-017 restent à corriger par l'UX Designer et l'analyste. Constats faibles : les minors des revues de code (libellé de tuile sans style label, jeton timeline-pad inventé, titre du message d'état variable, jetons h3 hors du tableau de DESIGN.md) sont des reprises de polish, sans critère en échec. La valeur pour le product owner, le design reconnu sur chaque écran construit, reste portée de bout en bout.
  - Remplace : ftr-010#d15
  - Décidé par : product
  - Verdict : acceptée
  - Tests d'acceptation : agf-studio-acceptance@49471838c4ef657e4a80d03541c08b0fb5b97418
- **d17** · 2026-11-01 · Passage au statut done confirmé : Chaque décision qui vaut pour tout le produit a été reportée dans les décisions permanentes du PRD ou dans l'architecture comme ADR, en citant cette feature.
  - Raison : confirmé par product owner d'agf-studio (clôture demandée le 2026-11-01 ; ftr-010#d1 est portée par les requirements req-015, req-016 et req-030 qu'elle précise, les autres décisions sont de revue, de découpage ou de processus ; req-068 à req-075 actives ; ftr-010#q1 fermée)
  - Décidé par : product owner d'agf-studio (clôture demandée le 2026-11-01 ; ftr-010#d1 est portée par les requirements req-015, req-016 et req-030 qu'elle précise, les autres décisions sont de revue, de découpage ou de processus ; req-068 à req-075 actives ; ftr-010#q1 fermée)

## Questions ouvertes
