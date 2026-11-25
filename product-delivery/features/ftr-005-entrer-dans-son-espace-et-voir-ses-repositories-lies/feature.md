---
id: ftr-005
type: feature
title: Entrer dans son espace et voir ses repositories liés
status: done
template_version: 8
slice: null
budget_days: null
opportunity: null
outcomes: []
depends_on: []
---

# ftr-005 · Entrer dans son espace et voir ses repositories liés

## Pourquoi

Le cadrage du 2026-10-20 appelle l'affichage des repositories liés un point « très important » `[déclaré]` (product owner d'agf-studio, `src-001`, transcription), et le product owner le veut dans la tranche locale maintenant `[déclaré]` (product owner d'agf-studio, 2026-10-21).
Sur le poste, connexion éteinte, l'espace est le seul déclaré dans la configuration du poste (`prd#d41`, `adr-025`) ; aujourd'hui l'utilisateur arrive sur un écran « Choix du vault » qui liste les vaults configurés, et aucun écran ne montre un repository `[observé]` (`agf-studio-front:src/app/artifacts/vault-picker.component.ts`, `agf-studio-front:src/app/app.routes.ts`).
Les product owners et les business analysts de l'équipe d'agf-studio sont concernés : ils ne devraient ni choisir un vault ni ouvrir `agf-method/config.toml` pour savoir où est le code de leur produit (`jrn-010`).
La feature vient après `ftr-003`, dont elle prolonge la lecture du vault, et avant que `ftr-002` ait besoin de l'espace ouvert dès l'arrivée `[hypothèse]` ; elle ne dépend d'aucune des deux.
Elle sert `out-001` indirectement, en rendant l'espace lisible, sans le déplacer elle-même.

## Résultat attendu

Un product owner ouvre agf-studio et arrive dans son espace, avec ses repositories liés et le rôle de chacun, sans rien configurer.

## Solution

**Dans le périmètre**

- L'ouverture de l'application sur l'espace déclaré dans la configuration du poste, avec son aperçu ; quand cet espace ne s'ouvre pas, l'application dit lequel (`cap-administration`, `req-028`).
- L'affichage des repositories liés de l'espace : pour chaque repository que le vault déclare, son nom, son remote sans credential, sa branche et son rôle (`cap-administration`, `req-027`).

**Exclu**

- La connexion par un jeton GitHub collé et les jetons GitLab : `ftr-007`, connexion allumée du profil local (`prd#d41`, `adr-025`).
- Plusieurs espaces sur le serveur et le choix des repositories liés par un membre (`req-044`) : `ftr-001`, tranche partagée (`prd#d41`).
- Déclarer, modifier ou supprimer un repository lié, et écrire dans un repository : le vault déclare, agf-studio lit (`req-027`).
- Le statut de synchronisation de la documentation avec l'outil de documentation rétro (`opp-021`).

**Contraintes et pièges**

- Le vault se lit par les scripts d'agf-method, `resolve.py --config` pour les repositories qu'il déclare (`prd#d5`, `adr-015`).
- Le remote est montré sans le credential qu'il contient (`req-027#ac4`).
- Accessibilité de l'écran : `req-038`.
- Le rôle d'un repository est le champ `kind` de son artefact repository (`product-knowledge/architecture/repositories/<nom>.md`, dont l'identifiant est le nom déclaré), lu par les scripts d'agf-method comme le dit le contrat `repositories`, jamais dans une section de l'architecture (`req-027#d2`, `architecture#d3`, `ftr-005#d16`).

## Évolutions d'interface

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| `repositories` | `repositories.yaml` | compatible |  |

`repositories` est la nouvelle route `GET …/vaults/{vault}/repositories` de la section « Contrats » de l'architecture.
`vaults` est déjà écrit pour `ftr-003` (`vaults.yaml`) ; `req-028` en réduit l'usage à l'espace déclaré sans en changer la forme, et cette feature n'en écrit donc aucun fichier.

## Terminé quand

1. À l'ouverture de l'application, l'aperçu de l'espace déclaré s'affiche avec la liste de ses artefacts, sans écran de choix de vault (`req-028#ac2`).
2. Un espace dont le dossier est introuvable, n'est pas un vault ou ne se lit pas à temps est nommé dans le message de l'application, qui n'affiche aucun artefact d'un autre espace (`req-028#ac3`, `req-028#ac4`, `req-028#ac5`).
3. L'affichage des repositories liste chaque repository que le vault déclare avec son nom, son remote et sa branche, et dit qu'aucun repository n'est lié quand le vault n'en déclare aucun (`req-027#ac1`, `req-027#ac2`).
4. Un repository que le vault déclare ensuite apparaît quand l'utilisateur ouvre de nouveau l'affichage (`req-027#ac3`).
5. Un remote qui contient un identifiant et un mot de passe s'affiche sans eux (`req-027#ac4`).
6. Chaque repository montre comme rôle le champ `kind` de son artefact repository, et un repository qu'aucun artefact repository ne décrit est listé sans rôle, avec une mention qui le dit (`req-027#ac5`, `req-027#ac6`).

## Hypothèses

- Le délai de 10 secondes de la lecture de la liste des artefacts est celui de `req-028`, que le product owner doit encore confirmer `[hypothèse]`.

## Décisions

- **d2** · 2026-10-21 · Revue cas limites (lentille edge-case-hunter) de la feature et de req-027 et req-028 : verdict passable. Dimensions : valeur et résultat attendu correcte ; périmètre et hors périmètre solide ; terminé quand correcte (six contrôles, chacun cite son critère) ; contrats correcte (une route nouvelle, compatible) ; décisions et questions correcte. Constats. Élevée : la section Contrats et les conventions de l'architecture citent req-028#ac4 pour la lecture en échec ou trop lente, qui est req-028#ac5 (les critères gardent leurs numéros, le premier est retiré) ; le fichier repositories.yaml citait ac2, ac3 et ac4 pour l'introuvable, le pas un vault et la lecture en échec, il est corrigé en ac3, ac4 et ac5 comme les contrats de ftr-003 (ftr-005#q8). Moyenne : aucun critère ne dit ce qui s'ouvre quand la configuration du poste ne déclare aucun espace ou en déclare plusieurs (ftr-005#q5) ; l'architecture sans section Repositories ou illisible n'est pas traitée, seul un repository non décrit l'est (req-027#ac6, ftr-005#q6) ; req-027#ac4 ne couvre que l'identifiant et le mot de passe d'un remote https, pas un jeton seul ni un remote qui n'est pas une URL (ftr-005#q7). Faible : jrn-010 (étapes s1 et s2) décrit encore le choix entre plusieurs vaults, critère que req-028 a retiré ; la feature ne cible aucun KPI, ce qui est permis. Aucun constat critique, aucune question bloquante.
  - Raison : Gate de la feature : la lentille edge-case-hunter doit avoir tourné avant validated. Revue faite par exécution headless, sans correction du fond des requirements : les constats moyens sont des questions ouvertes non bloquantes ; le constat élevé relève de l'architecte (section Contrats) et de l'UX designer (jrn-010) pour la correction des artefacts qu'ils possèdent.
  - Décidé par : exécution headless
- **d3** · 2026-10-21 · Revue de l'architecte sur ftr-005 (exécution headless, 2026-10-21) : verdict passable, la feature respecte les décisions en vigueur (adr-015, adr-025, adr-004) et le contrat repositories.yaml est cohérent avec la section Contrats ; aucun constat critique ni élevé ; trois constats moyens (la lecture du rôle dans la table Repositories de l'architecture par le back end est provisoire au sens d'adr-015 et doit être nommée telle dans la story, faute de script ; la clé de l'espace déclaré vient de la route vaults, à préciser avec ftr-005#q5 ; le cas « section Repositories absente » n'a pas de champ dans le contrat) et deux faibles (citations req-027#ac5 et ac6 à compléter dans le contrat ; la sortie de resolve.py --config, qui peut porter un credential, ne doit pas être journalisée).
  - Raison : Ligne de porte « l'architecte l'a aussi relue si elle touche l'architecture » : la feature ajoute la route repositories ; revue consignée dans le rapport 04b de la coordination.
  - Décidé par : exécution headless
- **d5** · 2026-10-21 · Les citations de req-028 dans la prose de l'architecture sont alignées sur les critères (404 ac3, 422 ac4, 503 ac5) le 2026-10-21 ; adr-015 citait déjà ac5.
  - Raison : Réponse à ftr-005#q8, correction faite par le passage architecte 04b.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d6** · 2026-10-21 · Passage au statut validated confirmé : 3 à 6 contrôles « terminé quand » sont écrits, chacun observable sans ouvrir une story. ; Le périmètre a au moins une entrée sous « hors périmètre ». ; La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions ; l'architecte l'a aussi relue si elle touche l'architecture. ; Aucune question ouverte ne bloque le découpage en stories.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d7** · 2026-10-22 · Découpage [hypothèse] en 1 story de contrat et 5 stories de comportement : sty-033 applique le contrat repositories (back) ; sty-034 est la balle traçante (liste nom, remote, branche, vide, réouverture, req-027#ac1 à ac3, back et front) ; sty-035 retire le credential du remote (ac4, back) ; sty-036 montre le rôle ou la mention « non décrit » (ac5, ac6, back et front) ; sty-037 ouvre l espace déclaré (req-028#ac2, front) ; sty-038 nomme l espace qui ne s ouvre pas (req-028#ac3 à ac5, front). En parallèle après sty-034 : sty-035, sty-036, sty-037 (champs et fichiers distincts) ; sty-038 suit sty-037. Aucun spike, aucun périmètre différé. Les clones des repositories sont absents du vault : une question ouverte sur sty-033 (back) et sty-034 (front) ; les questions ftr-005#q5, q7 et q9 sont portées par sty-037, sty-035 et sty-034. Les stories restent draft jusqu à l Accept.
  - Raison : Le cadre du découpage : tranche fine qui traverse back et front d abord, puis un critère ou un groupe de critères par story, chaque critère de req-027 et req-028 cité une fois ; la route repositories est la seule évolution de contrat.
  - Décidé par : exécution headless
- **d9** · 2026-10-22 · The breakdown workflow has cut the feature's stories.
  - Raison : Revue ftr-005#d8 : six stories sty-033 à sty-038, couverture des critères de req-027 et req-028 vérifiée par transition.py.
  - Décidé par : reviewer
- **d11** · 2026-10-22 · Each breaking change has a decision saying why a compatible change was not possible, with the architect's analysis of the impact on the consumers.
  - Raison : Revue ftr-005#d8 : la seule évolution de contrat, repositories, est compatible ; aucun changement cassant.
  - Décidé par : reviewer
_9 décisions remplacées, voir l'historique._

- **d13** · 2026-10-22 · La confirmation de l'évolution du contrat repositories sous les quatre angles (ftr-005#d10) est retirée : l'angle architecte ne la confirme plus, car le champ role du contrat est lu dans une section « Repositories » de l'architecture qui n'existe pas, le rôle d'un repository étant le kind de son artefact repository (ftr-005#d12).
  - Raison : Revue de conception ftr-005#d12, constat critique sur le contrat repositories : la confirmation de d10 reposait sur ftr-005#d8, que d12 remplace.
  - Remplace : ftr-005#d10
  - Décidé par : reviewer
- **d16** · 2026-10-22 · Le rôle d'un repository est le champ kind de son artefact repository de product-knowledge/architecture/repositories/, dont l'identifiant est le nom déclaré, lu par les scripts d'agf-method ; quand aucun artefact repository ne porte ce nom, ou que son kind est absent ou vide, le repository est renvoyé avec role null et traité comme non décrit (req-027#ac6) ; le contrat repositories n'ajoute aucun champ pour ce cas.
  - Raison : req-027#d2 et architecture#d3 : il n'y a pas de section « Repositories » dans l'architecture, ftr-005#d4 en parlait encore (constat élevé de ftr-005#d15) ; l'Architect a repris le contrat repositories.yaml sur le champ kind (links.py repositories, clé kind). Garder le contrat sans champ pour ce cas reprend la réponse à ftr-005#q6 [déclaré] (product owner d'agf-studio, 2026-10-21, par délégation).
  - Remplace : ftr-005#d4
  - Décidé par : PM (agf-feature, séance du product owner d'agf-studio)
- **d17** · 2026-10-22 · Le contrat repositories.yaml, repris par l'Architect, lit le rôle dans le champ kind de l'artefact repository (req-027#d2, ftr-005#d16) : sty-033 recopie donc une règle juste dans le fichier OpenAPI du back end, et le contrat reste la source à ne pas modifier. Pour la factory, agf-ticket reprend sty-033 avant sa construction : c1 gagne un « Et » qui vérifie que la description du champ role suit le champ kind et vaut null sans artefact ou sans kind, la Description redevient une phrase, et le chemin s'écrit product-knowledge/architecture/repositories/ (constats de sty-033#d5).
  - Raison : Répond à ftr-005#q10 : la correction demandée (« faire reprendre le contrat par agf-architecture avant sty-033 ») est faite dans contracts/repositories.yaml, qui ne cite plus de section « Repositories ».
  - Décidé par : PM (agf-feature, séance du product owner d'agf-studio)
- **d18** · 2026-10-22 · La feature groupe req-028 (ouvrir l'espace déclaré dans la configuration) et req-027 (lister les repositories liés avec leur rôle) pour la tranche locale (prd#d41), sur le profil local, connexion éteinte, d'adr-025 ; l'affichage des repositories liés quitte ftr-001 pour elle, le choix des repositories liés (req-044), par tout membre, reste dans ftr-001, et la connexion par jeton et les jetons GitLab sont dans ftr-007. Pour la factory : sty-033 recopie le contrat repositories repris (ftr-005#d17) ; sty-037 cite adr-025 d'avant le regroupement pour l'espace déclaré dans la configuration du poste. [déclaré] (product owner d'agf-studio, 2026-10-21 et 2026-10-22)
  - Raison : Reprend ftr-005#d1 avec les décisions en vigueur : prd#d41 remplace prd#d32, la règle est portée par adr-025 ; tout membre choisit les repositories liés (réponse du product owner du 2026-10-22). La feature ne dépend ni de ftr-003 ni de ftr-002 et ne déplace aucun KPI directement.
  - Remplace : ftr-005#d1
  - Décidé par : PM (agf-feature, séance du product owner d'agf-studio)
- **d19** · 2026-10-22 · Quand la configuration du poste ne déclare aucun espace, l'application n'ouvre rien et affiche le message d'état de sc-001#st2 (« Aucun espace n'est déclaré. », phrase en [hypothèse]) ; quand elle en déclare plusieurs, cas que la tranche locale n'attend pas (prd#d41, adr-025), elle ouvre le premier déclaré, dans l'ordre où la route vaults les renvoie, sans écran de choix et sans montrer les autres [hypothèse].
  - Raison : Aucune source ne tranche : req-028 ne décrit que « l'espace déclaré » et retire le choix entre espaces (ac1) ; sty-037#q1 propose le premier déclaré, sc-001#st2 donne le message pour zéro espace (experience#q15 le dit non décrit par un requirement) et le contrat vaults renvoie les vaults « dans l'ordre de la configuration » [observé] (agf-studio-back:contracts/openapi.yaml, listVaults). Ce qui renverserait cette hypothèse : un critère de req-028 que pose le product owner (par exemple refuser une configuration à plusieurs espaces). À proposer à agf-capability pour req-028, hors des fichiers de ftr-005.
  - Alternatives écartées : Refuser de démarrer sur une configuration à plusieurs espaces : écarté, aucune source n'en parle et l'application resterait inutilisable pour une simple ligne de trop.
  - À revoir le : 2026-11-20
  - Décidé par : business analyst
- **d20** · 2026-10-22 · Le remote d'un repository lié est envoyé sans credential : pour une adresse http ou https, tout ce qui précède l'hôte (identifiant et mot de passe, identifiant seul, jeton seul), les paramètres d'adresse et le fragment sont retirés ; pour une autre adresse à schéma (`ssh://git@hôte/…`), seul le mot de passe est retiré ; un remote qui ne se lit pas comme une adresse à schéma (`git@example.org:produit/api.git`, chemin local) est envoyé tel que le vault le déclare (req-027#ac1) [hypothèse].
  - Raison : req-027#ac4 ne couvre que l'identifiant et le mot de passe d'une adresse https ; le contrat repositories exige que le credential soit retiré avant l'envoi, jamais seulement masqué, et laisse la forme illisible « à préciser ». Retirer tout ce qui précède l'hôte est le choix prudent, un jeton pouvant tenir lieu d'identifiant ; une adresse `git@hôte:chemin` ou un chemin local ne porte pas de credential. Ce qui renverserait cette hypothèse : un product owner qui ne veut retirer que l'identifiant et le mot de passe (sty-035 reprend alors son seul critère req-027#ac4). À proposer à agf-capability pour req-027, hors des fichiers de ftr-005.
  - Alternatives écartées : Ne retirer que l'identifiant et le mot de passe d'une adresse https : écarté, un jeton seul avant l'hôte ou en paramètre s'afficherait.
  - À revoir le : 2026-11-20
  - Décidé par : business analyst
- **d21** · 2026-10-22 · Les stories qui lisent la sortie de resolve.py --config (sty-034, sty-035) ne l'écrivent dans aucun journal, brute ou après retrait du credential, et ne la rendent que par la route repositories ; la phrase de journalisation des Conventions de l'architecture qui l'interdit, parce que cette sortie peut porter un remote avec credential, est proposée à l'Architect, et aucune de ces stories n'attend son écriture [hypothèse].
  - Raison : La règle d'entreprise « aucun jeton ni secret dans les journaux » (ck:7-securite#7-7-journalisation-securite/ce-qu-il-ne-faut-jamais-journaliser@32371ae) et les Conventions (« jamais renvoyés ni journalisés », adr-019) visent les jetons et les conversations, pas le remote d'un vault ; adr-015 borne les appels sans parler des journaux, et req-032 ne vise que les jetons. Ce qui renverserait cette hypothèse : l'Architect juge la règle déjà couverte par la règle d'entreprise ; la phrase se pose alors par agf-architecture sur ARCHITECTURE.md, fichier que cette passe ne touche pas.
  - À revoir le : 2026-11-20
  - Décidé par : Architect
- **d23** · 2026-10-22 · Each contract change in « Évolutions de contrat » is confirmed by the developer, the UX designer, the PM and the architect, and each confirmation is recorded in the decisions.
  - Raison : Revue de conception ftr-005#d22 : la seule évolution, le contrat repositories (compatible), est confirmée sous les quatre angles ; développeur : la forme (nom, remote, branche, role nullable, erreurs 404, 422, 503) se recopie dans le fichier OpenAPI (sty-033) ; UX designer : role null a son état sc-009#st2 ; product manager : le contrat couvre req-027#ac1 à ac6 ; architecte : le rôle est le champ kind de l'artefact repository joint par links.py repositories (req-027#d2, architecture#d3), ce qui lève la réserve de ftr-005#d13.
  - Décidé par : reviewer
- **d24** · 2026-10-22 · Revue de conception de ftr-005 et de ses stories sty-033 à sty-038, cinquième passe (lentille adversarial, angles développeur, UX designer, product manager, architecte) : Verdict global : bon. Aucun fichier de ftr-005, de req-027, de req-028, de sc-009 ni de l'architecture n'a changé depuis ftr-005#d22 ; seule sty-055 de ftr-007 a changé, sans effet sur cette feature. Dimensions : développeur correcte ; UX designer mince ; product manager correcte ; architecte correcte. Constats. Moyenne : sty-034 cite toujours req-027#ac4 « comme ftr-005#d20 le précise », donc toute la règle de retrait du credential que ftr-005#d7 et sty-035 (c1 à c3) donnent à sty-035 (correction : agf-ticket retire req-027#ac4 et ftr-005#d20 de sty-034, ou ne lui garde que l'identifiant et le mot de passe https). Moyenne : sc-009 n'a toujours que st1 et st2, aucun état pour les réponses 404, 422 et 503 de la route repositories, et aucune story ne dit ce que montre l'écran des repositories quand la route échoue (correction : agf-ux ajoute l'état d'erreur à sc-009, que sty-034 cite). Faible : la description du champ remote de repositories.yaml ne retire que l'utilisateur et le mot de passe d'une URL https et dit la forme d'un remote illisible « à préciser », alors que ftr-005#d20 la précise (jeton seul, paramètres, mot de passe ssh, adresse sans schéma) ; sty-033 recopiera cette description en retard dans le fichier OpenAPI du back end (correction : agf-architecture aligne la description du champ remote sur ftr-005#d20). Faible : le 503 de repositories.yaml cite req-028#ac5, qui porte sur la liste des artefacts, pour la lecture de la configuration (correction : agf-architecture cite adr-015 seul ou un critère de req-027). Faible : le kind acceptance s'afficherait tel quel comme rôle, question suivie par architecture#q40 (correction : agf-ux dit le libellé dans sc-009). Faible : req-028 cite encore adr-025 et prd#d32, et req-027#d1 lit encore le rôle dans une section « Repositories » (correction : agf-capability). Faible : sty-038 cite sc-001#st4, état « non décrit » sans rapport avec ses critères (correction : la retirer). Verdicts des stories : sty-033, sty-035, sty-036, sty-037 et sty-038 excellent ; sty-034 bon. Les lignes de porte de la découpe (ftr-005#d9) et de l'évolution de contrat (ftr-005#d23) restent confirmées.
  - Raison : Revue de conception de la factory avant l'Accept, cinquième passe sur un design inchangé ; aucune correction appliquée par le relecteur, les constats restants sont à reprendre par agf-ticket (sty-034, sty-038), agf-ux (sc-009), agf-architecture (repositories.yaml) et agf-capability (req-027, req-028). Aucun constat critique ni élevé.
  - Remplace : ftr-005#d22
  - Décidé par : reviewer
- **d26** · 2026-10-22 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque évolution de contrat de « Évolutions de contrat » est confirmée par le Developer, le UX designer, le PM et l'Architect, et chaque confirmation est enregistrée dans les décisions. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par product
  - Décidé par : product
- **d27** · 2026-10-22 · Le fichier de contrat repositories.yaml devient un fichier partiel : il ne garde que paths (la route GET /api/v1/vaults/{vault}/repositories) et components.schemas (LinkedRepository, Problem), sans openapi ni info, valeurs inchangées.
  - Raison : Le stage contract de la CI de sty-033 a échoué deux fois (même empreinte contract) : le fichier était un document OpenAPI complet (openapi et info) alors que sa ligne de « Évolutions de contrat » dit compatible ; le script ci/contract le prenait pour un nouveau contrat et remplaçait la base du back end par ce seul fichier (« le contrat généré diffère du contrat agréé »). La convention du skill devops bpi-tools-devops-ci-scripts (SKILL.md ligne 106) et agf-architecture (« Contract changes of a feature », point 2) veulent qu'un contrat existant ne porte que les sections modifiées. Le code du builder était juste.
  - Décidé par : Architect
- **d28** · 2026-10-23 · Verdict : acceptée. Nouvelle acceptance de ftr-005 en cours de build, tests d'acceptance agf-studio-acceptance@053060103ba1f8587a0a8b135cd92bb9392f42a5, qui remplacent agf-studio-acceptance@6b7cd6bd11372b9c9e909e7358ad67c373fb1679 ; le périmètre du build reste figé. Verdict global : bon. Dimensions : valeur et résultat attendu correcte (sans KPI, permis) ; périmètre et hors périmètre solide (inchangé depuis ftr-005#d25) ; terminé quand solide (six contrôles, chacun cite son critère de req-027 ou req-028) ; découpage correcte (sty-033 à sty-037 done, sty-038 in-progress, couverture inchangée) ; contrats correcte (repositories compatible, ftr-005#d23 tient : ftr-005#d27 réduit repositories.yaml à un fichier partiel, valeurs inchangées) ; décisions depuis le verdict précédent correcte (ftr-005#d26 et ftr-005#d27 revues, et sty-037#d8 qui corrige la pile d'acceptation sans changer le front).
  - Raison : Constats. Aucun critique ni élevé. Moyenne : la colonne Story de « Évolutions de contrat » est toujours vide alors que ftr-005#d7 donne le contrat repositories à sty-033 (correction : agf-feature écrit sty-033 dans la ligne à la demande d'agf-breakdown). Moyenne : sc-009 n'a toujours aucun état pour les erreurs 404, 422 et 503 de la route repositories (correction : agf-ux, ftr-005#d24). Faible : la pile d'acceptation a changé pour sty-037 (sty-037#d8, fronts relayés vers leur propre back end) ; les nouveaux tests agréés portent cette correction sans changer un critère de req-027 ni de req-028. Faible : les hypothèses ftr-005#d19, d20, d21 et sty-038#d5 (10 secondes) restent à revoir le 2026-11-20, et les constats faibles de ftr-005#d24 restent à reprendre par leurs skills. Aucun de ces constats n'empêche de finir le build.
  - Remplace : ftr-005#d25
  - Décidé par : product
  - Verdict : acceptée
  - Tests d'acceptation : agf-studio-acceptance@053060103ba1f8587a0a8b135cd92bb9392f42a5
- **d29** · 2026-11-01 · Passage au statut done confirmé : Chaque décision qui vaut pour tout le produit a été reportée dans les décisions permanentes du PRD ou dans l'architecture comme ADR, en citant cette feature.
  - Raison : confirmé par product owner d'agf-studio (d20 et d21 portées par adr-010 acceptée ; d16 et d17 par ARCHITECTURE.md et architecture#d3 ; clôture confirmée le 2026-11-01)
  - Décidé par : product owner d'agf-studio (d20 et d21 portées par adr-010 acceptée ; d16 et d17 par ARCHITECTURE.md et architecture#d3 ; clôture confirmée le 2026-11-01)

## Questions ouvertes
