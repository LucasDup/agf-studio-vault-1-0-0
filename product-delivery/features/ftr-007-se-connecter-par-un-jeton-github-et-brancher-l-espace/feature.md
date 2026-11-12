---
id: ftr-007
type: feature
title: "Se connecter par un jeton GitHub et brancher l'espace démo sur le poste"
status: ready
opportunity: null
budget_days: null
template_version: 8
slice: null
outcomes: []
depends_on: [ftr-005, ftr-010, ftr-015]
---

# ftr-007 · Se connecter par un jeton GitHub et brancher l'espace démo sur le poste

## Pourquoi

Le product owner d'agf-studio veut tout le branchement d'un espace sur le poste, sauf le SSO de l'entreprise, qui est la partie difficile (`prd#d41`) `[déclaré]` : se connecter avec un jeton GitHub, entrer dans l'espace d'un trigramme « démo », y saisir les jetons GitLab.
Les product owners et les business analysts de l'équipe d'agf-studio sont concernés : aujourd'hui l'application s'ouvre sans connexion sur l'espace déclaré (`ftr-005`) et aucun écran ne reçoit un jeton GitLab `[observé]`.
La feature prend à `ftr-001` tout ce qui ne dépend pas du SSO ; l'usage du jeton et du push par les conversations est dans `ftr-008`, qui vient après `ftr-002` ; `ftr-001` garde la connexion par le SSO, que le spike `spk-002` essaie, et l'habilitation par l'annuaire.

## Résultat attendu

Sur son poste, un membre de l'équipe colle son jeton GitHub, entre dans l'espace démo s'il est sur la liste, y saisit les deux jetons GitLab et voit quand ils expirent, sans SSO ni serveur.

Aucun KPI : la feature prépare la tranche partagée sans déplacer elle-même `out-001` `[hypothèse]`.

## Solution

**Dans le périmètre**

- La connexion en collant un jeton GitHub fine-grained de son compte, ses refus, la durée et la revérification de la session, et la déconnexion (`cap-acces`, `req-058`).
- L'entrée dans l'espace du trigramme démo selon la liste de comptes de la configuration du poste, et le refus des autres comptes (`cap-acces`, `req-042`).
- La saisie des deux jetons GitLab de l'espace démo, le refus d'un jeton du code qui donne un droit d'écriture, et le suivi de leur expiration (`cap-administration`, `req-043`, `req-045`), dans l'écran d'administration (`sc-013`).

**Exclu**

- La connexion par le SSO de l'entreprise et GitHub OAuth : `ftr-001`, `adr-003`, `spk-002`.
- L'habilitation par l'annuaire de l'entreprise (`prd#d28`) et les espaces d'autres trigrammes que démo : tranche partagée.
- Le choix des repositories de code liés (`req-044`) : l'espace montre ceux que le vault déclare (`ftr-005`).
- Le setup guidé (`ftr-004`).
- Le contrôle d'appartenance à l'organisation : un jeton du compte ne le permet pas, la liste de logins en tient lieu sur le poste, raccourci supposé pour démarrer (`adr-005`) ; il reste à `ftr-001` (`req-041`).
- Les conversations avec la connexion allumée : jeton Copilot, commits signés, push du vault au « OK » (`req-059`, `ftr-008`).
- La conversation avec la connexion éteinte : `ftr-002`, inchangée (`adr-025`).

**Contraintes et pièges**

- La connexion est un réglage du profil local, éteint par défaut ; allumée, elle suit `adr-025` et `adr-005` : jeton fine-grained du compte avec « Copilot Requests », classement des réponses de GitHub, revérification du jeton, espaces tirés de la configuration, trigramme démo seul.
- Le jeton GitHub ne quitte la mémoire du back end que vers les conteneurs de session de son utilisateur, comme jeton Copilot, par l'entrée standard au lancement sur le poste ; il n'est ni stocké durablement, ni renvoyé, ni journalisé (`adr-005`, `adr-028`, `req-032`).
- Les jetons GitLab sont chiffrés au repos selon `adr-019` (`req-033`) ; connexion allumée, le back end ne démarre pas sans la clé de chiffrement ni la clé du pseudonyme (`adr-025`, `adr-018`).
- Le produit distingue utilisateur et viewer ; dans cette tranche locale, tout compte de la liste démo est utilisateur et peut saisir les jetons GitLab (`prd#d51`). Les droits viewer et les espaces multiples sont préparés dans ftr-026.
- La fondation persistante se construit et se teste indépendamment de l'activation : sty-089 fournit le service des espaces ; le profil local complet n'est activé qu'avec ftr-015, conformément à adr-018 et adr-025. La phase locale actuelle reste sans MongoDB.
- Une date s'affiche en JJ/MM/AAAA (`experience#d7`).
- Les écrans réutilisent le socle livré par ftr-010 et sty-065 : tokens globaux et trois polices locales ; aucune réinstallation du design system n'est nécessaire [observé].

## Évolutions d'interface

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| `session` | `session.yaml` | compatible | sty-047 |
| `spaces` | `spaces.yaml` | compatible | sty-048 |
| `space-gitlab-tokens` | `space-gitlab-tokens.yaml` | compatible | sty-049 |

## Terminé quand

1. Sur le poste, un jeton fine-grained valide connecte son compte, et le jeton n'est plus affiché ; la déconnexion, l'arrêt du back end, une nouvelle connexion, 8 heures écoulées ou un jeton révoqué ferment la session et ramènent à la connexion ; sans connexion allumée, l'espace s'ouvre comme avant (`req-058#ac1`, `req-058#ac5` à `req-058#ac8`, `req-058#ac10` à `req-058#ac13`).
2. Un jeton vide, classique ou refusé, et GitHub injoignable ou à sa limite, sont refusés chacun avec son propre message, sans aucun espace affiché (`req-058#ac2`, `req-058#ac3`, `req-058#ac4`, `req-058#ac9`).
3. Un compte de la liste du trigramme démo, quelle que soit la casse de son login, voit et ouvre l'espace démo ; un compte hors de la liste ou retiré de la liste ne le voit pas, son accès direct est refusé, il lit qu'il faut demander l'accès, et un vault sans espace reste fermé (`req-042#ac1` à `req-042#ac6`).
4. Dans l'espace démo, deux jetons GitLab valides sont enregistrés sans être réaffichés ; un jeton vide, un jeton du code à portée d'écriture, un jeton du vault en lecture seule ou sur un autre repository, un jeton refusé par GitLab et une saisie concurrente ne sont pas enregistrés (`req-043#ac1` à `req-043#ac7`, `req-043#ac9`).
5. Chaque jeton montre sa date d'expiration ou « Sans expiration », l'avertissement à 14 jours de l'échéance, ses bornes à 15 jours et au jour même, et l'état expiré ; un jeton qui ne se déchiffre plus avec la clé du poste est à saisir de nouveau, et une inspection du stockage ne trouve aucun jeton en clair (`req-045#ac1` à `req-045#ac7`, `req-043#ac8`, `req-033`, `req-032`).

## Hypothèses

- Une session dure au plus 8 heures, et le jeton est revérifié après 15 minutes sans contrôle [hypothèse].

## Décisions

- **d1** · 2026-10-22 · La feature prend à ftr-001 la connexion, l'accès à l'espace et les jetons GitLab, sans le SSO de l'entreprise : connexion par un jeton GitHub collé, trigramme démo à liste de comptes, saisie et suivi des deux jetons GitLab. Le SSO est essayé par spk-002 dans ftr-001.
  - Raison : Choix du product owner le 2026-10-22 (prd#d41) : la saisie des jetons GitLab est simple, le SSO est la partie difficile, et un spike dit s'il faut demander une ouverture à l'équipe de l'entreprise.
  - Alternatives écartées : prd#d40, connexion seule sans jetons GitLab : écartée par le product owner. Le choix des repositories liés (req-044) : laissé à ftr-001, l'espace montre ceux que le vault déclare (ftr-005).
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-10-22 · Revue d'architecture de ftr-007 : conforme sous l'exception adr-005 (proposée). Trois contrats nouveaux et compatibles, ajoutés à la section « Contrats » : session, spaces, space-gitlab-tokens ; la connexion ne s'active que par la configuration du poste, ce qui laisse inchangées les routes de ftr-003 et ftr-005 quand elle est éteinte. Les jetons GitLab sont chiffrés avec une clé donnée par une variable d'environnement, versionnée, et le back end ne démarre pas sans elle quand la connexion est active (adr-005, req-033). Le SSO reste à la tranche partagée (adr-003, architecture#q31), essayé par spk-002.
  - Raison : Le contrôle d'identité et d'appartenance est celui d'adr-003, seul le moyen d'obtenir le jeton change ; la revue cas limites a fixé les codes d'erreur, la durée de session et le contrôle de concurrence dans les contrats.
  - Alternatives écartées : Rendre la connexion obligatoire sur le poste : écarté, cela casserait l'ouverture directe de ftr-005 et les contrats de ftr-003. Garder les jetons GitLab en clair sur le poste : écarté, req-033 s'applique à toute tranche.
  - Décidé par : Architect (agf-architecture, séance du product owner d'agf-studio)
- **d3** · 2026-10-22 · Revue cas limites (edge-case-hunter) de ftr-007 et de ses requirements : mince avant correction, correcte après. 18 constats, dont 4 élevés, tous corrigés : req-058 gagne ac7 à ac14 (jeton non autorisé pour le SSO, durée de session de 8 heures, appartenance revérifiée, limite de requêtes de GitHub, jeton vide, nouvelle connexion, session perdue dans un autre onglet, connexion désactivée) ; req-042 gagne ac4 à ac6 (casse du login, liste relue, vault sans espace fermé) ; req-043 gagne ac4 à ac9 (jeton du vault en lecture seule ou sur un autre repository, jeton du code jugé sur ses portées, saisie concurrente, jeton indéchiffrable, jeton vide) ; req-045 gagne ac4 et ac5 (jeton expiré, sans expiration) ; contrats, adr-005, sc-011 et sc-013 suivent.
  - Raison : Revue faite par un relecteur en contexte neuf ; les corrections restent dans le périmètre de la feature.
  - Décidé par : PM (agf-feature, séance du product owner d'agf-studio)
- **d4** · 2026-10-22 · Passage au statut validated confirmé : 3 à 6 contrôles « terminé quand » sont écrits, chacun observable sans ouvrir une story. ; Le périmètre a au moins une entrée sous « hors périmètre ». ; La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions ; l'architecte l'a aussi relue si elle touche l'architecture. ; Aucune question ouverte ne bloque le découpage en stories.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-10-22 · ftr-007 revient en draft : la revue de l'exception adr-005 la refuse, et la revue d'architecture ftr-007#d2 avait manqué deux contradictions. adr-025 (accepted) dit du profil local « aucune connexion, aucun jeton GitLab » ; adr-003 et adr-024 font du jeton GitHub la licence Copilot du conteneur de session, ce que le jeton collé ne tranche pas. À régler avant un nouveau validated : une adr qui remplace adr-025, l'usage du jeton pour Copilot, l'endpoint, le type et la portée du jeton, le point de revérification de l'appartenance, et le contrat session (201 sans corps).
  - Raison : Revue de l'adr-005 (vérification et adversariale) en contexte neuf, verdict « refuser » ; une feature validated ne se change qu'en revenant en draft, et la factory ne doit pas la découper avant.
  - Décidé par : Architect (agf-architecture, séance du product owner d'agf-studio)
- **d6** · 2026-10-22 · Troisième revue de ftr-007 (porte des adr-005 et adr-025, cas limites de req-058 et req-059), en contexte neuf : les deux adr à accepter après corrections, req-058 correcte, req-059 mince ; corrections faites : canal du jeton par l'entrée standard du conteneur, conteneurs liés à la session qui les lance et arrêtés à sa fermeture, trigramme démo imposé au démarrage, un trigramme par clone, configuration relue et synchronisée à chaque contrôle, « OK » refusé sans jeton du vault utilisable, clés exigées dans les deux réglages, contrôle des secrets avant commit, req-058#ac13 et req-059#ac8 à ac11. Reporté : l'effet d'adr-025 sur les stories de ftr-002 (architecture#q, non bloquante).
  - Raison : Revue en contexte neuf ; les corrections restent dans le périmètre de la feature et des deux adr.
  - Décidé par : PM (agf-feature, séance du product owner d'agf-studio)
- **d7** · 2026-10-22 · req-059 (conversations et push du vault, connexion allumée) quitte ftr-007 pour ftr-008, qui dépend de ftr-002 et de ftr-007 ; ftr-007 ne dépend plus que de ftr-005.
  - Raison : Choix du product owner le 2026-10-22 : la factory découpe la connexion, l'espace démo et les jetons GitLab sans attendre ftr-002.
  - Alternatives écartées : Garder req-059 dans ftr-007 : écarté, toute la feature aurait attendu ftr-002.
  - Décidé par : product owner d'agf-studio
- **d8** · 2026-10-22 · Passage au statut validated confirmé : 3 à 6 contrôles « terminé quand » sont écrits, chacun observable sans ouvrir une story. ; Le périmètre a au moins une entrée sous « hors périmètre ». ; La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions ; l'architecte l'a aussi relue si elle touche l'architecture. ; Aucune question ouverte ne bloque le découpage en stories.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d9** · 2026-10-22 · Correction de lecture de ftr-007#d3 : req-058 a gagné ac7 à ac13, non ac7 à ac14 ; la limite de requêtes de GitHub est dans ac4, et aucun critère de req-058 ne porte le jeton non autorisé pour le SSO de l'organisation.
  - Raison : req-058 s'arrête à ac13 [observé] ; ftr-007 est validated, ftr-007#d3 ne se corrige donc pas (entries.py correct le refuse) ; le cas du jeton non autorisé pour le SSO est signalé à agf-capability.
  - Décidé par : PM (agf-feature, séance du product owner d'agf-studio)
- **d10** · 2026-10-22 · Découpage [hypothèse] en 3 stories de contrat, 1 story de fondation du design et 7 stories de comportement. Contrats (back, en chaîne car ils modifient le même fichier OpenAPI) : sty-047 session, sty-048 spaces, sty-049 space-gitlab-tokens. Fondation du front : sty-050, tokens et polices du design system, dont dépendent les écrans de sty-051 et sty-055. Balle traçante : sty-051 (jeton valide connecte, connexion éteinte par défaut, req-058#ac1 et ac12, back et front). Après sty-051, en parallèle : sty-052 (refus de connexion, ac2 à ac4 et ac9), sty-053 (fermeture de la session, ac5 à ac8, ac10, ac11, ac13), sty-054 (espace démo et refus des autres comptes, req-042#ac1 à ac6). Puis sty-055 (saisie et refus des jetons GitLab, req-043#ac1 à ac6 et ac9), puis en parallèle sty-056 (saisie concurrente, req-043#ac7) et sty-057 (expiration, req-045#ac1 à ac7 et req-043#ac8). Aucun spike. Périmètre différé : aucun au-delà du hors périmètre de la feature (SSO, annuaire, req-044, ftr-004, req-059 dans ftr-008). Les clones des repositories sont absents du vault : une question ouverte sur sty-047 (back) et sty-050 (front). Une question bloquante sur sty-055 : la dépendance MongoDB et l'agrégat espace ne sont livrés par aucune story d'une feature prête (architecture#q29). Les stories restent draft jusqu'à l'Accept. Un relecteur indépendant reste à lancer.
  - Raison : Le cadre du découpage : tranche fine qui traverse back et front d'abord, un contrat par story, puis un groupe de critères par story ; chaque critère des quatre requirements est cité une fois, la couverture passe, aucune story ne dépasse 8 critères ; les stories de contrat et de fondation comptent à part du plafond de 8.
  - Décidé par : exécution headless
- **d11** · 2026-10-22 · Revue de conception de ftr-007 (développeur, UX designer, product manager, architecte ; critique et cas limites) : Verdict global : passable. Dimensions : développeur correcte, UX correcte, product manager correcte, architecte mince. Constat élevé, reporté (sty-055#q1) : le document espace qui porte les jetons GitLab chiffrés vit dans MongoDB (adr-018, proposed), que seule la première story de ftr-002 livre, alors que ftr-007 ne dépend plus que de ftr-005 (ftr-007#d7) ; sty-055, puis sty-056 et sty-057, ne peuvent pas se construire tant qu'une story de ftr-007 ou d'une feature dont elle dépend ne livre pas la dépendance MongoDB et l'agrégat espace (architecture#q29). Constats moyens, reportés : la revérification de session ferme la session sur « toute autre réponse que 200 », ce qui inclut un 403 ou 429 de limite de GitHub que req-058#ac4 classe comme injoignable (session.yaml, req-058#ac13) ; « Contraintes » et req-058 citent adr-025, superseded, au lieu de son successeur ; sc-011 et sc-013 sont encore draft. Constats faibles, reportés : le délai de 14 jours est encore une hypothèse dans « Hypothèses » et dans space-gitlab-tokens.yaml (expiringSoon) alors que req-045 le dit confirmé par le product owner ; sty-053 attribue à ftr-007#d6 les hypothèses de 15 minutes et de 8 heures, qui sont dans « Hypothèses » ; le PUT space-gitlab-tokens n'a pas de réponse pour un If-Match absent ; « Terminé quand » 5 cite req-045#ac1 à ac5, sans ac6 et ac7 que sty-057 couvre. Aucune correction appliquée.
  - Raison : Revue de conception du reviewer de la factory, en contexte neuf, sur la feature, ses requirements, ses trois contrats et ses onze stories.
  - Décidé par : reviewer
- **d12** · 2026-10-22 · The breakdown workflow has cut the feature's stories.
  - Raison : Onze stories écrites (sty-047 à sty-057), la couverture de req-042, req-043, req-045 et req-058 passe (transition.py).
  - Décidé par : reviewer
- **d13** · 2026-10-22 · Each contract change in « Évolutions de contrat » is confirmed by the developer, the UX designer, the PM and the architect, and each confirmation is recorded in the decisions.
  - Raison : Les contrats session, spaces et space-gitlab-tokens sont relus sous les quatre angles : compatibles, routes et codes cohérents avec req-042, req-043, req-045, req-058, sc-011 et sc-013 ; les réserves (revérification à la limite de GitHub, If-Match absent, délai de 14 jours) sont dans le verdict de revue, aucune ne change la forme du contrat.
  - Décidé par : reviewer
- **d14** · 2026-10-23 · Les fichiers de contrat session.yaml, spaces.yaml et space-gitlab-tokens.yaml deviennent des fichiers partiels : ils ne gardent que `paths` et `components`, sans `openapi` ni `info`, chaque valeur inchangée. Les trois lignes de « Évolutions de contrat » (sty-047, sty-048, sty-049) sont compatible et le back end sert un seul contrat, agf-studio-back:contracts/openapi.yaml : un fichier existant ne porte que les sections modifiées.
  - Raison : Même cause que ftr-005#d27 et ftr-006#d14 : un fichier OpenAPI complet sous une ligne compatible est pris par le script ci/contract pour un nouveau contrat et remplace la base du back end, ce qui a bloqué sty-033, sty-058 et sty-059. Règle de agf-architecture, « Contract changes of a feature », point 2, et adr-004 (« une feature qui change ensuite des routes écrit ses propres fichiers, avec les seules sections changées »). Comparaison des clés gardées avec les fichiers d'avant : égales.
  - Décidé par : Architect
- **d15** · 2026-11-01 · [déclaré] sty-089 devient une fondation de livraison partagée au backlog, avec le même ID et ses six critères ; sty-055 garde sa dépendance et ftr-015 réutilise la frontière de persistance. La préparation des credentials et celle du runtime peuvent ainsi avancer sans confondre leur activation avec la construction du service des espaces.
  - Raison : Décision de l'orchestrateur : fondation MongoDB commune aux espaces et aux credentials, sans réduction du périmètre final ni activation du profil complet avant adr-025.
  - Décidé par : architect
- **d16** · 2026-11-01 · [déclaré] Le socle de design de ftr-010 est déjà livré : sty-050 est un doublon abandonné, les écrans réutilisent sty-065. Les fondations persistante et cipher sty-089 et sty-091 sont done ; leur présence remplace l'ancien blocage MongoDB de sty-055. La dépendance ftr-015 rend explicite l'activation du profil complet : les stories indépendantes se construisent en parallèle, sans prétendre livrer la feature activée avant son runtime.
  - Raison : Décisions de l'orchestrateur après lecture de main front 43da53a et backend 3c4dbde. Correction de req-043#ac8 encore proposed selon adr-019, références et contrats de pannes réconciliés ; aucun périmètre utilisateur retiré.
  - Décidé par : analyst
- **d17** · 2026-11-01 · Verdict global : bon. Revue indépendante critique, cas limites et architecture du contenu préparé : structure, contenu et couverture corrects. Parcours vérifiés : connexion désactivée, vide/classique/refusée/indisponible, remplacement ciblé et durée absolue, revérification indisponible conservant la session, habilitation retirée, vault non lié, mutation concurrente, clé retirée versus ancienne clé conservée, bornes 14/15 jours et jour même. Corrections bornées issues de cette revue appliquées par les skills propriétaires : doublon sty-050, anciennes questions de clones et référence sty-053, req-043#ac8 proposed, pannes stockage/chiffrement et écriture incertaine ; elles ne sont pas présentées comme une seconde revue indépendante. Les contrats session, spaces et space-gitlab-tokens sont confirmés sous les angles développement, UX, produit et architecture ; launch gate et Origin restent exigés, aucun jeton ne ressort. ftr-015 reste un prérequis de l'activation réelle.
  - Raison : Lecture des quatre requirements et de leurs critères, trois fragments d'interface, dix stories restantes, ADR005/018/019/025 et fondations livrées. Aucun constat élevé restant ; l'absence de KPI est une recommandation non bloquante. Le reviewer est un agent délégué distinct des auteurs initiaux, non une approbation humaine.
  - Décidé par : reviewer
- **d18** · 2026-11-01 · The feature checklist passes.
  - Raison : Gate vérifié par la revue ftr-007#d17 ; décision de validation de l'orchestrateur après les corrections bornées explicitement attribuées. Aucun crédit humain ni seconde revue inventée.
  - Décidé par : reviewer
- **d19** · 2026-11-01 · Every requirement that names this feature in its `features` passes the requirement checklist.
  - Raison : Gate vérifié par la revue ftr-007#d17 ; décision de validation de l'orchestrateur après les corrections bornées explicitement attribuées. Aucun crédit humain ni seconde revue inventée.
  - Décidé par : reviewer
- **d20** · 2026-11-01 · The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions.
  - Raison : Gate vérifié par la revue ftr-007#d17 ; décision de validation de l'orchestrateur après les corrections bornées explicitement attribuées. Aucun crédit humain ni seconde revue inventée.
  - Décidé par : reviewer
- **d21** · 2026-11-01 · The architect has also reviewed the feature, because it touches the architecture (it changes an interface, or it or a requirement naming it cites an adr).
  - Raison : Gate vérifié par la revue ftr-007#d17 ; décision de validation de l'orchestrateur après les corrections bornées explicitement attribuées. Aucun crédit humain ni seconde revue inventée.
  - Décidé par : reviewer
- **d22** · 2026-11-01 · Passage au statut validated confirmé : La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions. ; L'Architect a aussi relu la feature, parce qu'elle touche l'architecture (elle change une interface, ou elle ou un requirement qui la nomme cite un adr).
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d23** · 2026-11-01 · The breakdown workflow has cut the feature's stories.
  - Raison : Revue ftr-007#d17 des dix stories restantes et des trois contrats, corrections autorisées par l'orchestrateur ; coverage calculée complète, dépendances acycliques, ftr-015 reste préalable à l'activation. Les quatre angles sont une revue déléguée, pas quatre approbations humaines.
  - Décidé par : reviewer
- **d24** · 2026-11-01 · Each interface change in « Évolutions d'interface » is confirmed by the developer, the UX designer, the PM and the architect, and each confirmation is recorded in the decisions.
  - Raison : Revue ftr-007#d17 des dix stories restantes et des trois contrats, corrections autorisées par l'orchestrateur ; coverage calculée complète, dépendances acycliques, ftr-015 reste préalable à l'activation. Les quatre angles sont une revue déléguée, pas quatre approbations humaines.
  - Décidé par : reviewer
- **d25** · 2026-11-01 · Every decision recorded since the feature became `validated`, the breakdown's scope changes included, is reviewed in the acceptance verdict.
  - Raison : Revue ftr-007#d17 des dix stories restantes et des trois contrats, corrections autorisées par l'orchestrateur ; coverage calculée complète, dépendances acycliques, ftr-015 reste préalable à l'activation. Les quatre angles sont une revue déléguée, pas quatre approbations humaines.
  - Décidé par : reviewer
- **d26** · 2026-11-01 · Verdict global : bon. Acceptation du découpage réconcilié : 35 critères couverts, trois stories de contrat et sept de comportement, doublon sty-050 abandonné, MongoDB et chiffrement livrés. Les trois contrats sont confirmés ; les décisions d16 à d24 et les corrections de cette séance sont relues. Les stories indépendantes peuvent se construire en parallèle, sans activer ni déclarer terminée la feature avant ftr-015.
  - Raison : Acceptation explicite de l'orchestrateur fondée sur la revue indépendante et les corrections attribuées, les checks sans constat et la couverture calculée. Aucun test d'acceptation applicatif nouveau n'est prétendu dans cette préparation.
  - Décidé par : product
  - Verdict : acceptée
- **d27** · 2026-11-01 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque évolution d'interface de « Évolutions d'interface » est confirmée par le Developer, le UX designer, le PM et l'Architect, et chaque confirmation est enregistrée dans les décisions. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d28** · 2026-11-02 · [déclaré] Le build backend de sty-051–054 garde la connexion désactivée par défaut et active le contrôle de lancement quand la connexion est explicitement allumée. Le mode local-ephemeral ancien est refusé avec cette connexion car ses credentials et conteneurs sont globaux ; les conversations authentifiées restent fermées jusqu'au fournisseur ftr-015/ftr-008. Le jeton GitHub reste uniquement en mémoire, chiffré et lié au contexte typé [session, sessionId, github-token] ; le pseudonyme reste le HMAC stable de l'identifiant GitHub avec une clé séparée. Les habilitations démo se relisent dans un fichier externe borné à chaque accès, sans cache de la liste, sans rôle tech lead ni viewer inventé.
  - Raison : Choix explicitement acceptés par l'orchestrateur pour préserver les frontières adr-005/018/025 et ne pas simuler une propriété de conteneur absente. Le fichier de contrôle contient uniquement trigram, vault et logins ; absent signifie aucun accès et illisible ou malformé ferme l'accès. Cette préparation ne prétend ni l'activation du runtime complet ni la livraison GitLab de sty-055.
  - Décidé par : exécution headless
- **d29** · 2026-11-02 · [déclaré] Le demandeur racine autorise l’extension compatible de listSpaces : capabilities.gitlabCredentials, booléen optionnel, vaut vrai uniquement lorsque le service explicite de credentials est activé pour le lien espace/vault courant et autorisé. Faux ou absent interdit au front les requêtes automatiques de métadonnées, la navigation de configuration et les avertissements de tokens manquants. Cette disponibilité ne décrit ni la présence d’un token ni une habilitation. Un accès direct autorisé au service désactivé répond 404 gitlab-credentials-disabled ; login-disabled et les contrôles de session/espace conservent leur priorité. Le mode authentifié de lecture sans persistance reste silencieux et utilisable.
  - Raison : [observé] La réalisation sty-055 découvre une disponibilité optionnelle que le contrat accepté ne rendait pas observable ; extension additive autorisée par le demandeur racine, sans activation du runtime ftr-015.
  - Décidé par : exécution headless
- **d30** · 2026-11-02 · [déclaré] Le demandeur racine autorise la migration du cookie opaque de session vers Path=/api afin de couvrir /api/v1 et /api/v2. Une connexion réussie et une déconnexion réussie expirent aussi l’ancien cookie homonyme Path=/api/v1. HttpOnly, SameSite=Strict, Secure sous HTTPS, le launch gate et le contrôle Origin exact restent exigés. Les cookies de session ambigus ne donnent aucune authentification ; la déconnexion invalide les credentials de tous les identifiants de session valides reçus et n’expire les deux chemins qu’après arrêt prouvé de leurs conteneurs. En cas d’échec de cet arrêt, DELETE répond 503 session-unavailable : les credentials sont invalidés et les références opaques sont conservées uniquement pour réessayer le nettoyage, sans authentification utilisable. Cette adaptation est le prérequis anticipé de sty-105 nécessaire à sty-053 ; elle ne livre ni l’activation sty-106 ni la feature complète.
  - Raison : [observé] Le Path=/api/v1 du contrat source excluait les routes /api/v2 ; la réalisation de sty-053 expose un arrêt de conteneur qui peut échouer et ne doit jamais être annoncé terminé. Migration et réponse d’échec autorisées explicitement par l’orchestrateur, sémantique confirmée avec le réalisateur. Protection du cookie maintenue selon ck:7-securite#7-5-securite-frontend-typescript/stockage-des-tokens-cote-client@9530241 [document]. La revue indépendante du contrat et de l’implémentation reste à exécuter ; aucun statut ni verdict de revue n’est changé.
  - Décidé par : architect
- **d31** · 2026-11-05 · adr-028 remplace adr-024 (acceptée le 2026-11-05) ; les règles citées sont inchangées, seul l'ordre de la clôture change.
  - Raison : Mise à jour de la citation dans les contraintes de la feature.
  - Décidé par : PM

## Questions ouvertes
