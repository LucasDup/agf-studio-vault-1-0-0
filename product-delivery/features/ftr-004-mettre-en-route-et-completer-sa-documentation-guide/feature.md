---
id: ftr-004
type: feature
title: Mettre en route et compléter sa documentation, guidé
status: ready
template_version: 5
kpis: [kpi-001]
depends_on: [ftr-002, ftr-005, ftr-007]
---

# ftr-004 · Mettre en route et compléter sa documentation, guidé

## Pourquoi

Le premier usage de la plateforme est de finir la documentation du produit pour s'en servir dans une future feature, et la prise en main doit être ultra facile, sans configuration `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `cap-administration#d4`, `cap-administration#d5`).
Les product owners et les business analysts d'un trigramme font ce travail ensemble ; chaque membre suit son propre guide de premier usage (`ftr-004#d15`, `ftr-004#d17`).

## Résultat attendu

L'équipe d'un trigramme passe d'un espace branché à une documentation complète en suivant le setup guidé et la progression, sans aide extérieure.

| KPI | Valeur de départ | Cible | Date cible | Garde-fou |
|---|---|---|---|---|
| kpi-001 | référence de kpi-001 | chaque membre de l'équipe d'agf-studio actif avec un agent pendant la mise en route `[hypothèse]` | quatre semaines consécutives après le passage de ftr-002 à `done` (`kpi-001#d1`) | rétention à 4 semaines, nommée dans kpi-001 |

## Périmètre

**Dans le périmètre**

- Le guide de premier usage propre à chaque membre, en quatre étapes (connexions, repositories liés, inbox, démarrage), reprenable et qui peut être sauté (`jrn-012`, `ftr-004#d25`).
- Cloner sur le poste un repository de code déclaré (`req-066`) et joindre un fichier ou une archive ZIP à une conversation pour le déposer dans l'inbox (`req-067`).
- La progression de l'espace sur l'accueil et dans la navigation, dans l'ordre de la méthode, jusqu'à « Documentation complète » ; elle guide et ne bloque rien (`cap-administration#d6`, `jrn-014`).

**Hors périmètre**

- Les connexions elles-mêmes : la connexion par jeton et les jetons GitLab sont dans `ftr-007` ; le choix des repositories liés de la tranche partagée reste dans `ftr-001` (`req-044`), la feature ne clone que sur le poste (`req-066`, `ftr-004#d25`).
- L'étape « configuration » du guide : retirée (`ftr-004#d25`).
- L'étape « lier un espace Neurones » du guide : elle attend `ftr-009` (`ftr-004#d15`).
- Les types de la livraison dans la progression : seuls ceux de la connaissance produit comptent (`jrn-012#d1`).
- Un état de l'espace « en attente de nouvelles opportunités » ou une question automatique du super agent à la fin : retirés (`jrn-014#d2`).
- La connexion par le SSO et l'habilitation par l'annuaire de la tranche partagée (`prd#d41`) : la feature tourne sur le profil local, connexion allumée ou éteinte (`adr-070`, `ftr-004#d21`, `ftr-004#d23`).

**Contraintes**

- Chaque étape qui écrit un artefact passe par une conversation et « OK » (feature de la discussion avec un agent, `adr-042`).

## Évolutions de contrat

| Contrat | Fichier | Nature | Story |
|---|---|---|---|
| `space-setup` | `space-setup.yaml` | compatible | |
| `space-progress` | `space-progress.yaml` | compatible | |

`space-setup` et `space-progress` sont de nouvelles routes de la section « Contrats » de l'architecture, écrites en entier dans `contracts/` (`adr-058`).

## Terminé quand

1. Tout membre, tech lead ou non, ouvre son propre guide sur la première de ses quatre étapes non faite et fait chaque étape dans l'ordre qu'il choisit ; l'étape des connexions suit la présence, le déchiffrement et l'expiration des jetons, ou les variables du poste connexion éteinte (`req-046#ac1`, `req-046#ac6`, `req-046#ac8`, `req-046#ac9`).
2. Une étape faite pour l'espace est montrée faite dans le guide de chaque membre, y compris après une fusion faite sur un autre poste, au plus 60 s après, et redevient à faire quand sa cause disparaît ; un membre saute son guide pour lui seul et le reprend depuis la navigation ; quand les quatre étapes sont faites, la progression remplace le guide (`req-046#ac2`, `req-046#ac3`, `req-046#ac4`, `req-046#ac5`, `req-046#ac7`, `req-046#ac10`).
3. Un membre clone sur le poste, en lecture seule, un repository que le vault déclare, et le délie ; un jeton du code absent ou refusé, un repository injoignable ou non déclaré refusent le clone sans rien laisser, et rien n'est jamais écrit dans le repository (`req-066#ac1` à `req-066#ac9`).
4. Un membre joint un fichier ou une archive ZIP à une conversation : il n'entre dans `inbox/` de la branche principale que par « OK » ; un format, une taille, une archive dangereuse, chiffrée ou illisible sont refusés sans rien écrire, et un secret empêche tout commit (`req-067#ac1` à `req-067#ac12`).
5. La progression liste les dix types de la connaissance produit dans l'ordre de la méthode, chacun avec son compte « faits / total » ; « Documentation complète » ne s'affiche que quand chaque type est au vert ; un artefact retired ou dropped ne compte pas, une opportunity est faite quand un requirement non retired la cite ; la progression compte la fusion d'un autre poste au plus 60 s après, se dit indisponible quand le vault ne se lit pas, et ne bloque ni une conversation ni une feature (`req-047#ac1` à `req-047#ac9`).
6. L'équipe d'agf-studio passe de l'espace branché au premier PRD fusionné en suivant le guide (`jrn-012#s5`).

## Décisions

- **d2** · 2026-10-22 · Trois cas limites de la revue ftr-004#d3 reçoivent la valeur par défaut qui découle des textes, tant que le product owner n'a pas répondu [hypothèse] : deux membres qui font la même étape en même temps la rendent faite une seule fois pour tous ; l'étape inbox sans document à déposer est faite (jrn-012, variante « Aucun document à déposer ») ; la progression ne compte que les artefacts fusionnés dans le vault, pas ceux d'une conversation sans « OK » (jrn-014#s4).
  - Raison : Défauts lus dans req-046#ac2 (une étape faite l'est pour tous), dans les variantes de jrn-012 et dans jrn-014#s4 ; revue cas limites de la feature, exécution headless demandée par le coordinateur, 2026-10-22. À confirmer ou à remplacer par le product owner d'agf-studio avec les réponses à ftr-004#q3 et ftr-004#q5.
  - Décidé par : business analyst (exécution headless, coordinateur, 2026-10-22)
- **d3** · 2026-10-22 · Revue cas limites (lentille edge-case-hunter) de la feature et de req-046 et req-047 : verdict passable. Un constat élevé : req-047 n'a aucun critère qui prouve que la progression laisse ouvrir une conversation et créer une feature quand la documentation est incomplète (ftr-004#q1). Cinq moyens : le saut du setup (portée, qui, reprise, saut avant les connexions, et aucun contrôle « terminé quand » du saut) ftr-004#q2 ; la définition d'une étape faite et du setup terminé ftr-004#q3 ; les rôles et l'ordre des étapes ftr-004#q4 ; ce qui compte comme « au moins un artefact » ftr-004#q5 ; l'endroit d'affichage, le vault illisible et la fraîcheur de la progression ftr-004#q6. Trois cas limites reçoivent un défaut tagué [hypothèse] (ftr-004#d2). Un faible sans correction : la feature dépend de ftr-001 et ftr-002 mais l'étape des repositories liés montre ce que livre ftr-005 (req-027), qui n'est pas dans depends_on. Aucune question bloquante, aucune correction appliquée : req-046 et req-047 restent proposed. L'architecte n'a pas relu la feature, dont les contrats du setup et de la progression restent à définir (architecture#q33) : cette moitié de la ligne de gate n'est pas confirmée.
  - Raison : Gate de la feature : la lentille edge-case-hunter doit avoir tourné avant validated ; revue faite en exécution headless pour le coordinateur le 2026-10-22, requirements et feature lus en entier, bords parcourus par classes (rôles, transitions interdites, répétitions, actions concurrentes, rejets, bornes, données absentes).
  - Décidé par : business analyst (exécution headless, coordinateur, 2026-10-22)
- **d4** · 2026-10-22 · ftr-004 est validée avec réserves par le coordinateur, par délégation du product owner (2026-10-21) : la revue cas limites (d3) a ouvert q1 à q6, non bloquantes ; la liste de contrôle de la feature échoue sur les évolutions de contrat (« À définir par l'architecte »), la date cible du KPI et les alternatives de d1 ; les listes de contrôle de req-046 et req-047 échouent sur la couverture des rôles, des répétitions et des données absentes (q1 à q6) ; l'architecte n'a pas relu la feature. Ces trous sont confiés au découpage de la factory (revue de spec avec correction des requirements, étapes ux et architect) et le product owner relit ce découpage. La feature reste de la tranche partagée et dépend de ftr-001 et ftr-002 : sa construction attend leur avancement.
  - Raison : Le mainteneur a demandé le 2026-10-22 que ftr-004 soit découpée puis construite par la factory ; le workflow de design porte une revue de spec avec un tour de correction des requirements, et une validation sans réserve demanderait d'abord le travail du product owner sur q1 à q6.
  - Alternatives écartées : Attendre les réponses du product owner à q1-q6 avant de valider (rejeté : le mainteneur veut tester le découpage par la factory maintenant) ; valider sans réserve (rejeté : deux lignes de la porte ne tiennent pas).
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d5** · 2026-10-22 · Passage au statut validated confirmé : 3 à 6 contrôles « terminé quand » sont écrits, chacun observable sans ouvrir une story. ; Le périmètre a au moins une entrée sous « hors périmètre ». ; La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions ; l'architecte l'a aussi relue si elle touche l'architecture. ; Aucune question ouverte ne bloque le découpage en stories.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d6** · 2026-10-22 · Découpage en huit stories de comportement, sans story de mise en place ni de contrat ni spike, laissées en draft : progression sty-039 (traceur, back end et front end), sty-040, sty-041, sty-042 (front end) ; setup sty-043 (traceur du setup, back end et front end), sty-044, sty-045, sty-046. Deux chaînes en parallèle : la progression (sty-039 puis sty-040, sty-041, sty-042 en parallèle) et le setup (sty-043 puis sty-044 et sty-045 en parallèle, puis sty-046, qui attend aussi sty-039). Rôle builder partout ; repositories inférés des périmètres et de l architecture [hypothèse] (la progression et le setup lisent le vault par le back end et s affichent dans le front end). Portée reportée : les contrats du setup et de la progression (ftr-004#q7), la gestion des états quand le vault est illisible ou que le setup est terminé (ftr-004#q3, ftr-004#q6), les rôles qui peuvent sauter le setup (ftr-004#q2) : aucune story ne les tranche. sty-041 couvre par trois critères propres la partie de req-047 qu aucun critère ne prouve (ftr-004#q1) [hypothèse].
  - Raison : Découpage demandé en exécution headless par le coordinateur (2026-10-22) ; clones absents, donc état du code inconnu (sty-039#q1, sty-043#q1) ; Évolutions de contrat à définir par l architecte (architecture#q33).
  - Décidé par : exécution headless
- **d8** · 2026-10-22 · The breakdown workflow has cut the feature's stories.
  - Raison : Revue de spec : ftr-004#d6 découpe la feature en huit stories (sty-039 à sty-046) et la couverture des critères de req-046 et req-047 passe (transition.py).
  - Décidé par : reviewer
- **d9** · 2026-10-22 · Each breaking change has a decision saying why a compatible change was not possible, with the architect's analysis of the impact on the consumers.
  - Raison : Revue de spec : les deux lignes d'« Évolutions de contrat » (space-setup, space-progress) sont compatibles, de nouvelles routes sans consommateur existant ; aucun changement cassant n'appelle de décision.
  - Décidé par : reviewer
- **d11** · 2026-10-22 · Revue de design de ftr-004, nouveau passage (lentille critique, angles développeur, UX designer, product manager et architecte) sur la feature, req-046, req-047, sty-039 à sty-046, les contrats space-setup et space-progress et les écrans sc-012 et sc-015 : verdict bon. Corrigés depuis ftr-004#d7 : chemins d'échec 503 couverts (sty-039#c1, sty-043#c1), contrats cités par sty-039 et sty-043, questions des stories closes en décisions [hypothèse] (sty-039#d5, sty-043#d4), sty-041#c3 vérifiable par le champ subject du contrat conversations (sty-041#d5). Aucun constat critique ni élevé. Moyens : (1) space-progress fonde la fraîcheur (« vu à la lecture suivante, le HEAD ayant changé ») sur adr-027, superseded par adr-038, alors qu'adr-023, accepted, relit le HEAD au démarrage, sur « actualiser » et périodiquement ; les deux contrats citent adr-033, superseded par adr-043, pour le délai de 10 s (correction : citer adr-043 et adr-023, et aligner la fraîcheur sur adr-023 ou poser la question à l'architecte) ; (2) colonne Story vide dans « Évolutions de contrat », ftr-004#q7 périmée, et sty-044, sty-045, sty-046 utilisent getSpaceSetup ou updateSpaceSetup sans citer space-setup (correction : space-progress → sty-039, space-setup → sty-043 par agf-breakdown, clore q7, citer le contrat dans les trois stories) ; (3) sty-040 a un critère, sty-042, sty-043 et sty-046 deux, sous les 3 à 8 de la checklist, et aucune story ne couvre les refus 400 et 422 (setup-step-derived) d'updateSpaceSetup (correction : critères de borne et d'échec) ; (4) sty-044#c3 tranche ftr-004#q4 et sty-046 (démarrage fait par le PRD fusionné) tranche ftr-004#q3 sans décision [hypothèse] dans la story (correction : décisions [hypothèse] par agf-ticket) ; (5) sc-012 n'a pas d'identifiant de test pour reprendre le setup (sty-045#c1) ni pour déclarer inbox ou configuration faite (sty-044#c2) (correction : par agf-ux) ; (6) sty-041#c2 « comme si la documentation était complète » n'est pas un observable (correction : nommer la réponse attendue). Faibles : le schéma Problem des deux contrats dit « la même dans tous les contrats de ftr-003 » ; sty-041#c3 porte un comportement durable qu'aucun critère de req-047 ne porte ; la description de sty-043 fait deux phrases. Aucune correction appliquée ; la ligne de gate des évolutions de contrat n'est pas confirmée tant que le constat (1) tient.
  - Raison : Revue de spec de la factory sur le design de ftr-004 (agf-review, exécution headless, 2026-10-22) ; dimensions : développeur mince, UX designer correcte, product manager correcte, architecte correcte ; remplace le verdict de la revue précédente.
  - Remplace : ftr-004#d7
  - Décidé par : reviewer
_4 décisions remplacées, voir l'historique._

- **d12** · 2026-10-22 · Acceptation de ftr-004 pour la construction par le product manager, nouveau passage : verdict global bon. Les huit stories (sty-039 à sty-046), inchangées depuis ftr-004#d10, couvrent chaque critère de req-046 et req-047 (couverture vérifiée par transition.py) et les cinq contrôles « terminé quand ». La seule décision enregistrée depuis le verdict en vigueur, la revue de design ftr-004#d11 (verdict bon, aucun constat critique ni élevé), est relue ; ses constats moyens sont repris ci-dessous et n'empêchent pas la construction. Tests d'acceptation acceptés : agf-studio-acceptance@b145904136a5b12f18212806fe90fd1511d8d941.
  - Raison : Dimensions : valeur et résultat attendu correcte ; périmètre et couverture solide ; stories correcte ; contrats correcte ; décisions depuis le verdict en vigueur (d11) relues. Constats : [contrats] moyenne · space-progress et space-setup citent adr-027 et adr-033, tous deux superseded (par adr-038 et adr-043), et la fraîcheur de la progression (« vu à la lecture suivante ») ne suit pas adr-023 (ftr-004#d11 constat 1) — Correction : agf-architecture cite adr-043 et adr-023 dans les deux contrats et aligne la fraîcheur, ou répond à ftr-004#q6 ; tant que ce constat tient, la confirmation des évolutions de contrat reste à faire. [contrats] moyenne · colonne Story vide dans « Évolutions de contrat », ftr-004#q7 périmée, sty-044, sty-045 et sty-046 n'y citent pas space-setup — Correction : agf-breakdown remplit space-progress → sty-039, space-setup → sty-043, q7 close, contrat cité dans les trois stories. [stories] moyenne · sty-040 a un critère, sty-042, sty-043 et sty-046 deux, et aucune story ne couvre les refus 400 et 422 d'updateSpaceSetup (ftr-004#d11 constat 3) — Correction : agf-ticket ajoute critères de borne et d'échec. [stories] moyenne · sty-044#c3 et sty-046 tranchent ftr-004#q4 et ftr-004#q3 sans décision [hypothèse], et sty-041#c2 n'est pas observable — Correction : agf-ticket. [expérience] moyenne · sc-012 sans identifiant de test pour reprendre le setup ni déclarer inbox ou configuration faite — Correction : agf-ux. [hypothèses] moyenne · ftr-004#q1 à q6 restent ouvertes et les défauts de ftr-004#d2 sont des [hypothèse] — Correction : réponses du product owner avant la clôture. [livraison] faible · ftr-004#q8 (lecture bornée de .git/HEAD) et dépendance à ftr-002, encore validated — Correction : réponse devops avant le test 503, construction ordonnée après ftr-002. Aucun constat critique ni élevé.
  - Remplace : ftr-004#d10
  - Décidé par : product
  - Verdict : acceptée
  - Tests d'acceptation : agf-studio-acceptance@b145904136a5b12f18212806fe90fd1511d8d941
- **d13** · 2026-10-22 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque évolution de contrat de « Évolutions de contrat » est confirmée par le développeur, le UX designer, le PM et l'architecte, et chaque confirmation est enregistrée dans les décisions. ; Chaque changement cassant a une décision qui dit pourquoi un changement compatible n'était pas possible, avec l'analyse de l'architecte sur l'impact pour les consommateurs. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par product
  - Décidé par : product
- **d14** · 2026-10-22 · La progression guide et ne bloque jamais rien : tant qu'un type est à faire, une conversation s'ouvre et une feature se crée ; req-047 gagne le critère qui le prouve.
  - Raison : Réponse du product owner à ftr-004#q1, 2026-10-22.
  - Décidé par : product owner d'agf-studio
- **d15** · 2026-10-22 · Le setup guidé devient un guide de premier usage propre à chaque membre : il l'invite à brancher les repositories, à lier un ou plusieurs espaces Neurones, à déposer un ou deux documents dans l'inbox, et lui fait découvrir les fonctionnalités une à une ; chaque membre peut le sauter pour lui seul et le reprendre depuis la navigation ; une étape qu'un collègue a déjà faite pour l'espace (un repository branché) est montrée faite. Lier un espace Neurones demande sa propre feature : l'étape n'apparaît qu'une fois cette feature livrée.
  - Raison : Réponse du product owner à ftr-004#q2, 2026-10-22 : apprendre les fonctionnalités une à une et voir les possibilités ; le guide vaut pour agf-studio et peut-être pour agf-method.
  - Alternatives écartées : Un setup commun à l'espace, sauté pour tous (req-046 avant cette décision) : écarté.
  - Décidé par : product owner d'agf-studio
- **d17** · 2026-10-22 · Tout membre de l'espace voit et peut faire chaque étape, y compris les connexions, dans l'ordre qu'il veut ; le guide montre d'abord la première étape non faite, et une étape faite le reste tant que sa cause tient.
  - Raison : Réponse du product owner à ftr-004#q4, 2026-10-22 ; un seul droit par espace au MVP (prd#d29).
  - Alternatives écartées : Le tech lead d'abord, dans un ordre strict (req-046#ac1 avant cette décision) : écarté.
  - Décidé par : product owner d'agf-studio
- **d18** · 2026-10-22 · La progression devient une vue de la qualité du vault, un peu ludique : pour chaque type, un compte « faits / total » lu sur les statuts par les scripts d'agf-method (par exemple « PRD complet », « capabilities décrites 0/6 », « requirements prêts 30/50 »), recalculé à chaque lecture, pour donner envie de tout passer au vert. Un artefact retired ou dropped ne compte pas ; un document vivant créé vide ne compte pas comme fait.
  - Raison : Réponse du product owner à ftr-004#q2 et ftr-004#q5, 2026-10-22 : toujours montrer à l'utilisateur la qualité de son vault.
  - Alternatives écartées : Un type fait dès qu'il a un artefact (req-047 avant cette décision) : écarté. Un compte fondé sur la checklist de chaque type : écarté, plus lent à passer au vert.
  - Décidé par : product owner d'agf-studio
- **d19** · 2026-10-22 · Quand le vault ne se lit pas, la progression dit qu'elle est indisponible, jamais « à faire » ; elle se met à jour après chaque fusion dans l'espace et à la réouverture de la page.
  - Raison : Réponse du product owner à ftr-004#q6, 2026-10-22.
  - Alternatives écartées : Montrer le dernier état lu avec sa date : écarté.
  - Décidé par : product owner d'agf-studio
- **d20** · 2026-10-22 · Les réponses du product owner (ftr-004#d14 à d19) changent req-046 et req-047 : guide propre à chaque membre, étapes dans n'importe quel ordre et calculées à la lecture, progression comptée par type sur les statuts. Les stories sty-039 à sty-046, encore draft, sont à redécouper par la factory (agf-breakdown) sur les nouveaux critères ; la feature revient en validated dès que ses questions bloquantes q9 à q12 sont closes.
  - Raison : Une feature ready qui demande une reprise revient en validated ; le PM ne découpe pas, le découpage reste à la factory.
  - Décidé par : PM (agf-feature, séance du product owner d'agf-studio)
- **d21** · 2026-10-22 · La feature tourne sur le profil local, connexion allumée (adr-065), pour que le guide de premier usage soit propre à chaque membre connecté ; elle dépend de ftr-002, ftr-005 et ftr-007, plus de ftr-001 ; l'étape « lier un espace Neurones » du guide attend ftr-009, retenue hors de la remise à la factory ; la progression guide et ne bloque rien, sans état « en attente de nouvelles opportunités » ni question automatique du super agent.
  - Raison : prd#d41 remplace prd#d32 : la connexion par jeton et les jetons GitLab passent dans la tranche locale (ftr-007), ftr-001 ne garde que le SSO et l'habilitation par l'annuaire ; le guide propre à chaque membre (ftr-004#d15) demande un membre connecté ; l'étape des repositories liés montre ce que livre ftr-005 (req-027, constat faible de ftr-004#d3). Écart à trancher par le product owner : le texte de prd#d41 range encore le setup guidé dans la tranche partagée. La partie progression reprend ftr-004#d1 (cap-administration#d6, jrn-014#d2).
  - Alternatives écartées : Garder ftr-004 dans la tranche partagée et dépendre de ftr-001 : écarté, le SSO n'est pas sur le poste.
  - Remplace : ftr-004#d1
  - Décidé par : PM (agf-feature, séance du product owner d'agf-studio)
- **d22** · 2026-10-22 · Pour la factory, agf-breakdown redécoupe sty-039 à sty-046, coupées sur les anciens critères de req-046 et req-047 : le nouveau découpage cite chacun de req-046#ac1 à ac7 (guide propre à chaque membre, étapes dans n'importe quel ordre, étape faite pour tous, saut et reprise par membre, étape qui redevient à faire, remplacement par la progression) et de req-047#ac1 à ac7 (compte « faits / total » par type, documentation complète, type manquant, rien n'est bloqué, ce qui ne compte pas, progression indisponible, suivi des fusions) ; il tourne sur le profil local, connexion allumée (ftr-004#d21), et ne coupe pas l'étape Neurones (ftr-009) ; il demande à agf-feature de remplir la colonne Story d'« Évolutions de contrat » (space-progress et space-setup) et cite le contrat dans chaque story qui appelle sa route ; il reprend les constats moyens de ftr-004#d11 et ftr-004#d12 (critères de borne et d'échec d'updateSpaceSetup, décisions [hypothèse] dans les stories, critère observable pour sty-041#c2) ; agf-ticket abandonne (dropped) ou réécrit chaque story que le nouveau découpage ne garde pas. Le verdict ftr-004#d12 ne vaut plus pour ce découpage : une nouvelle acceptation suit.
  - Raison : ftr-004#d20 : les réponses du product owner (ftr-004#d14 à d19) changent req-046 et req-047 ; le PM ne découpe pas et n'écrit pas de ticket, le découpage reste à la factory ; ftr-004#q9 à q12 sont abandonnées pour cette raison.
  - Décidé par : PM (agf-feature, séance du product owner d'agf-studio)
- **d23** · 2026-10-22 · La feature est de la tranche locale (prd#d44) ; connexion éteinte, l'étape des connexions est faite quand la configuration du poste donne le jeton GitHub et les deux jetons GitLab valides (adr-070, req-046#ac8) ; le contrat space-setup suit adr-070 (l'architecte remplace l'état « sans objet »).
  - Raison : Réponses du product owner le 2026-10-22.
  - Décidé par : product owner d'agf-studio
- **d24** · 2026-10-22 · ftr-004 est retenue hors de la remise à la factory du 2026-10-22 : la factory ne la redécoupe ni ne la construit tant que ftr-004#q13 est ouverte. La feature reste au statut ready faute de transition directe vers draft, et le passage par validated demanderait de confirmer des lignes fausses.
  - Raison : Revue de contexte neuf du 2026-10-22 (verdict mince) ; décision du PM, à confirmer par le product owner.
  - Décidé par : PM (agf-feature, séance du product owner d'agf-studio)
- **d25** · 2026-10-22 · Réponses du product owner à ftr-004#q13 : le guide a quatre étapes, connexions, repositories liés, inbox et démarrage ; l'étape configuration est retirée. Chaque étape se calcule à la lecture : connexions faite quand les deux jetons GitLab sont présents, se déchiffrent et n'ont pas atteint leur date d'expiration (connexion allumée), ou sont donnés par l'environnement et acceptés au démarrage (connexion éteinte, adr-070) ; repositories liés faite quand au moins un repository déclaré par le vault est cloné en lecture seule, avec le jeton du code, et à jour sur le poste, hors du vault (req-066, adr-072), délier supprimant le clone ; inbox faite quand au moins un document est dans inbox/ de la branche principale, déposé en joignant un fichier ou une archive ZIP à une conversation, relu et validé par « OK », puis résumé par agf-inbox (req-067) ; démarrage faite quand un premier PRD est fusionné. Avec un jeton du vault, le back end relit la branche principale distante toutes les 60 s et avance le clone en avance rapide quand il n'a aucun travail local en cours, et le guide et la progression suivent (adr-071, req-046#ac2, req-047#ac7). Une opportunity est faite quand elle est listée dans promoted_opportunities de links.py overview, c'est-à-dire citée par un requirement qui n'est pas retired (req-047#ac9). req-044 reste le choix des repositories de la tranche partagée. Le redécoupage de ftr-004#d22 cite aussi req-046#ac8 à ac10, req-047#ac8 et ac9, req-066 et req-067 ; ftr-004#d24 ne retient plus la feature.
  - Raison : Réponses du product owner d'agf-studio du 2026-10-22 à ftr-004#q13 [déclaré], et constats de la revue de contexte neuf du 2026-10-22 (définition des jetons valides, opportunity promoted calculée). Les nouveaux requirements n'ont pas besoin de ftr-008 : le clone et la relecture du distant ne demandent que les jetons GitLab de ftr-007 ou de l'environnement (adr-070), et le dépôt dans l'inbox passe par la conversation et « OK » de ftr-002 ; depends_on reste [ftr-002, ftr-005, ftr-007].
  - Alternatives écartées : Garder l'étape configuration, toujours faite dans la tranche locale : écarté. Attendre ftr-001 et req-044 pour l'étape des repositories : écarté, le SSO n'est pas sur le poste. Attendre ftr-009 pour l'étape inbox : écarté. Laisser la fusion d'un autre poste invisible jusqu'à « actualiser » : écarté.
  - Remplace : ftr-004#d16
  - Décidé par : product owner d'agf-studio

## Questions ouvertes

- **q15** · 2026-10-22 · open · L'étape devops n'a rien changé ; constat du testeur : confirmer que l'image du back lit `.git/HEAD` du vault monté, avec un délai de lecture borné (10 s [hypothèse], adr-043). Sinon le blocage du tube nommé ne produit pas le 503. Il faudrait alors que la pile offre un autre moyen de ralentir la lecture du vault.
  - Posée par : PM (agf-feature, séance du product owner d'agf-studio)
  - Responsable : devops
  - Bloquante : non
