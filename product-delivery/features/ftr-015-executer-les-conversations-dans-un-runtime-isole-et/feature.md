---
id: ftr-015
type: feature
title: Exécuter les conversations dans un runtime isolé et durable
status: in-progress
template_version: 7
slice: null
kpis: []
depends_on: [ftr-002]
---

# ftr-015 · Exécuter les conversations dans un runtime isolé et durable

## Pourquoi

adr-025 fait dépendre l'entrée en vigueur du profil local complet d'une feature de runtime encore absente du suivi de livraison [document].
Les utilisateurs doivent conserver leur travail approuvé au redémarrage et les conversations doivent rester isolées avant d'activer les credentials et le serveur partagé.

## Résultat attendu

Un utilisateur retrouve le travail approuvé de sa conversation après un redémarrage, avec un résultat de publication explicite et sans accès aux autres sessions.

## Périmètre

**Dans le périmètre**

- Le runtime local complet des conversations et sa reprise selon adr-024 et adr-025.
- L'état durable des espaces et conversations, le chiffrement et les verrous nécessaires au runtime selon adr-018 et adr-019.
- La publication avec les seuls credentials prévus, l'isolation des sessions et le contrôle avant fusion.
- L'activation du profil complet seulement quand ces garanties sont vérifiées ensemble.
- Le clone de lecture propre à chaque espace, avancé après publication et relu à intervalle borné selon adr-023.

**Hors périmètre**

- L'authentification GitHub et la saisie des credentials : ftr-007.
- Le déploiement partagé et la mesure d'usage : ftr-014.
- Les fichiers joints, dont le transfert reste architecture#q44.

**Contraintes**

- Réutiliser le harnais existant ; appliquer adr-024 et adr-025 sans remplacer l'auxiliaire par le git du poste.
- Le profil local actuel garde ses garanties tant que le profil complet ne peut pas être activé.
- L'accord d'hébergement de MongoDB en entreprise reste architecture#q29 ; il ne constitue pas une preuve de validation du runtime local.

## Évolutions d'interface

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| `git-auxiliary` | `git-auxiliary.yaml` | compatible | sty-095 |
| `conversations` | `conversations-v2.json` | compatible | sty-096 |
| `conversations` | `conversations-v2-completion-reports-v1.json` | compatible | sty-101 |
| `conversations` | `conversations-v2-review-returns-v1.json` | compatible | sty-107 |
| `cli-continuity-control` | `cli-continuity-control-v1.json` | compatible | sty-107 |
| `conversations` | `conversations-v2-resolution-v1.json` | compatible | sty-102 |
| `git-auxiliary` | `git-auxiliary-resolution-1.2.0.yaml` | compatible | sty-102, sty-103 |

Le contrat interne 1.1 spécifie les payloads, résultats et fermeture gardée ; sty-090 a livré seulement l'enveloppe 1.0 et ne prend pas encore en charge `close`. sty-095 et sty-096 portent les deux évolutions d'interface. La famille publique v2 ajoute les conversations durables et leur découverte, sans modifier v1 éphémère ; sa migration cliente couvre tous les flux, sans repli sur v1 après un refus. La persistance, les séquences, le contrôle Docker en deux phases et le découpage sont décrits dans `product-knowledge/architecture/documents/runtime-isole-durable.md`. Aucune commande auxiliaire n'est exposée au navigateur.

Le supplément versionné 1.0.0 des rapports porte l'évolution publique 2.1.0 : histoire des completions par conversation, découverte paginée de toutes leurs tentatives et pages immuables des deux rapports exigés par req-101. Il ajoute trois lectures sans modifier les objets fermés ni les mutations du contrat v2 gelé. Le propriétaire backend l'applique au canonique `agf-studio-back:contracts/openapi.yaml` ; sty-101 porte le binding et sty-102 la continuation humaine, sans limiter cette dernière à quatre contrôles. Les bornes, le payload privé de rejeu chiffré, les projections masquées et la preuve d'un clone égal ou descendant sont définis dans ce supplément [document]. Aucun changement de statut ni preuve de livraison intégrée n'en découle.

Le supplément versionné 1.0.0 de résolution (évolution publique 2.3.0, sty-102) porte la continuation humaine de la fin de conversation : restitution intégrale des versions en conflit et de la résolution proposée lues à la demande dans le pod, reçu enfant durable par cycle humain, décisions humaines portées par des Operations enfants, retrait de la demande de fin distinct de la fermeture, preuves exactes liées à la confirmation. Il dépend du supplément interne 1.2.0 de git-auxiliary (sty-102 et sty-103), additif à 1.1.0 par le sélecteur `contract`, avec un canal de lecture signé et `ResumePayload.approvedMain` optionnel. Les deux fichiers sont gelés par ftr-015#d25, qui répond à q2 ; ils étendent le comportement des conversations ayant un reçu ouvert dans les seules limites de leur règle `behavioralExtension`. Aucun changement de statut ni preuve de livraison n'en découle [document].

Erratum de compatibilité de la base v2 : l'enum de `Operation.cause` inclut explicitement JSON `null`, conformément à sa nullabilité déjà déclarée. Aucun champ, chaîne existante, contrainte required, fermeture d'objet ou consentement n'est modifié ; l'empreinte de base du supplément est actualisée. Les opérations achevées avec `cause:null` et leur relecture dans l'histoire sont ainsi validables sans cause fictive [mesure].

## Terminé quand

1. Le redémarrage avec une publication en attente conserve le travail approuvé et ne le publie pas deux fois (req-089#ac1).
2. Une récupération impossible ne se présente jamais comme une réussite (req-089#ac2).
3. Une commande d'une ancienne génération ne modifie pas la conversation reprise (req-089#ac3).
4. Deux sessions simultanées satisfont le test d'isolation de req-031, aucun secret n'apparaît selon req-032 et le stockage satisfait req-033.
5. Une fusion concurrente qui introduit une erreur de cohérence est bloquée selon req-101, sans blocage indu pour une erreur déjà présente ou exclue.

## Hypothèses

- La fondation du runtime précède l'activation complète de ftr-007 et ftr-008 ; leur préparation peut avancer indépendamment [hypothèse].
- Les enablers partagés sty-089, sty-090 et sty-091 sont livrés ; sty-094 prépare la relecture distante commune avec ftr-027. Aucun ne prouve seul l'activation ni la livraison du runtime [observé].

## Décisions

- **d1** · 2026-11-01 · Correction de la revue indépendante autorisée par l’orchestrateur : la cible ajoute des routes publiques v2 pour ses conversations durables et garde v1 éphémère inchangée. Le commit suivi d’un push automatique et la fermeture définitive contredisent les promesses v1 ; une variation silencieuse était écartée. La migration de tous les flux du client et la découverte explicite font partie de l’activation. L’ordre interne close, ses gardes de refs et la reconstruction des revues depuis des objets Git retenus complètent les contrats ; sty-090 livré ne prend pas encore close en charge.
  - Raison : Écarts observés dans le contrat public courant face à adr-024/025 ; standard de version d’URL ck:2-architecture#2-3-conception-d-api-rest/versioning@524fcbd relu. Correction décidée par l’orchestrateur sur le constat du reviewer ; aucune approbation humaine ni réalisation attribuée.
  - Décidé par : reviewer
- **d2** · 2026-11-01 · Verdict global : bon — revue indépendante critique, cas limites et architecture de la feature et de ses requirements. Les payloads métier, intentions durables, reprise/fence, contrôle Docker isolé, approbation exacte et preuve distante couvrent les chemins nominaux, refus, concurrence, réponse perdue et récupération. Les écarts élevés ont été corrigés après décision de l’orchestrateur : close gardé, reconstruction immuable des revues et famille publique v2 avec migration complète du client. Les corrections sont écrites par ce reviewer, sans seconde revue indépendante revendiquée. OpenAPI et lint valides ; zéro erreur/avertissement sur les artefacts corrigés. Les accords de déploiement partagé restent hors activation locale ; aucune preuve d’implémentation runtime n’est revendiquée.
  - Raison : Validation acceptée par l’orchestrateur sur preuves de revue et corrections bornées. req-089, req-031/032/033 et req-101 ont été lus et vérifiés contre leur checklist ; q1 reçoit maintenant des contrats précis et une matrice de preuve. Une nouvelle revue indépendante portera le découpage créé ensuite.
  - Décidé par : reviewer
- **d3** · 2026-11-01 · The feature checklist passes.
  - Raison : Revue indépendante et corrections autorisées, verdict ftr-015#d2 ; accord de validation de l’orchestrateur. Gate effectivement vérifiée, pas une approbation humaine.
  - Décidé par : reviewer
- **d4** · 2026-11-01 · Every requirement that names this feature in its `features` passes the requirement checklist.
  - Raison : Revue indépendante et corrections autorisées, verdict ftr-015#d2 ; accord de validation de l’orchestrateur. Gate effectivement vérifiée, pas une approbation humaine.
  - Décidé par : reviewer
- **d5** · 2026-11-01 · The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions.
  - Raison : Revue indépendante et corrections autorisées, verdict ftr-015#d2 ; accord de validation de l’orchestrateur. Gate effectivement vérifiée, pas une approbation humaine.
  - Décidé par : reviewer
- **d6** · 2026-11-01 · The architect has also reviewed the feature, because it touches the architecture (it changes an interface, or it or a requirement naming it cites an adr).
  - Raison : Revue indépendante et corrections autorisées, verdict ftr-015#d2 ; accord de validation de l’orchestrateur. Gate effectivement vérifiée, pas une approbation humaine.
  - Décidé par : reviewer
- **d7** · 2026-11-01 · Passage au statut validated confirmé : La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions. ; L'Architect a aussi relu la feature, parce qu'elle touche l'architecture (elle change une interface, ou elle ou un requirement qui la nomme cite un adr).
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d8** · 2026-11-01 · Découpage formel créé : sty-095/096 portent les interfaces, sty-097 l’image/CI et sty-098 la persistance de conversation ; huit stories de comportement sty-099 à sty-106 livrent la cible entière. sty-099 est la première conversation navigateur avec deux vrais conteneurs et retour SSE durable. La migration cliente complète et l’activation sont explicites. Tous les tickets restent draft dans l’attente de la revue indépendante du découpage.
  - Raison : Découpage autorisé après validation par l’orchestrateur. Réutilise sty-089/090/091 et consomme sty-094 sans dupliquer son travail. Prérequis, dépendances et preuves bornés ; aucun accord externe de déploiement partagé ne remplace les preuves locales. Aucun second lecteur ni passage ready revendiqué.
  - Décidé par : architect
- **d9** · 2026-11-02 · Verdict global : bon — revue indépendante du découpage : couverture, prérequis, vérification et périmètre solides ; tranches correctes. Les douze stories gardent huit comportements, deux interfaces et deux enablers, avec une première conversation navigateur dans deux vrais conteneurs puis toute la migration cliente. Aucun constat élevé ou critique. Deux ambiguïtés moyennes ont été corrigées sur décision explicite de l’orchestrateur : contexte v2 requis et nullable sans normalisation implicite, et publication gardée du seul HEAD initial avant wip lors d’une première suspension sans approbation. Les corrections sont celles de ce reviewer, sans seconde revue indépendante revendiquée.
  - Raison : Les stories, requirements complets, contrats, ADR acceptées et code des fondations ont été relus ; couverture et graphe sans erreur. Les deux schémas OpenAPI et lint architecture passent, les artefacts ont zéro erreur/avertissement. sty-094 reste in-progress sous sa propre revue ; aucune preuve de runtime livré ni de fraîcheur distante ajoutée. L’orchestrateur a accepté le découpage sous condition de ces clarifications vérifiées.
  - Décidé par : reviewer
- **d10** · 2026-11-02 · Confirmation de spec par reviewer de l’interface git-auxiliary (git-auxiliary.yaml), évolution compatible, portée par sty-095. Réalisation : enveloppe livrée étendue à close et validation fermée ; UX : aucune opération interne exposée au navigateur ; produit : idempotence, première suspension et fermeture gardée préservent le travail ; architecture : HMAC/fence, single writer et absence de socket dans l’auxiliaire respectent adr-024/025.
  - Raison : Revue indépendante sous les quatre perspectives Developer, UX Designer, PM et Architect, conformément au mode factory ; acceptation explicite de l’orchestrateur après corrections bornées. Aucune participation ou approbation humaine inventée.
  - Décidé par : reviewer
- **d11** · 2026-11-02 · Confirmation de spec par reviewer de l’interface conversations (conversations-v2.json), évolution compatible, portée par sty-096. Réalisation : nouvelle famille v2 appliquée au contrat canonique, v1 inchangée ; UX : tous les parcours, brouillons et états incertains ont une représentation ; produit : parcours complet conservé sans repli ; architecture : découverte explicite et autorisation avant lecture/cache/SSE/mutation.
  - Raison : Revue indépendante sous les quatre perspectives Developer, UX Designer, PM et Architect, conformément au mode factory ; acceptation explicite de l’orchestrateur après corrections bornées. Aucune participation ou approbation humaine inventée.
  - Décidé par : reviewer
- **d12** · 2026-11-02 · The breakdown workflow has cut the feature's stories.
  - Raison : Gate effectivement vérifiée lors de cette revue indépendante : douze stories et couverture contrôlées, deux interfaces examinées sous les quatre perspectives et confirmations consignées, toutes décisions depuis validated et corrections acceptées revues. Accord explicite de l’orchestrateur ; crédit reviewer du mode factory, sans approbation humaine.
  - Décidé par : reviewer
- **d13** · 2026-11-02 · Each interface change in « Évolutions d'interface » is confirmed by the developer, the UX designer, the PM and the architect, and each confirmation is recorded in the decisions.
  - Raison : Gate effectivement vérifiée lors de cette revue indépendante : douze stories et couverture contrôlées, deux interfaces examinées sous les quatre perspectives et confirmations consignées, toutes décisions depuis validated et corrections acceptées revues. Accord explicite de l’orchestrateur ; crédit reviewer du mode factory, sans approbation humaine.
  - Décidé par : reviewer
- **d14** · 2026-11-02 · Every decision recorded since the feature became `validated`, the breakdown's scope changes included, is reviewed in the acceptance verdict.
  - Raison : Gate effectivement vérifiée lors de cette revue indépendante : douze stories et couverture contrôlées, deux interfaces examinées sous les quatre perspectives et confirmations consignées, toutes décisions depuis validated et corrections acceptées revues. Accord explicite de l’orchestrateur ; crédit reviewer du mode factory, sans approbation humaine.
  - Décidé par : reviewer
- **d15** · 2026-11-02 · Acceptation du découpage de ftr-015 : douze stories, huit tranches de comportement, interfaces et enablers distincts, première conversation réelle puis cible complète. Verdict global : bon. Toutes les décisions depuis validated, y compris d8 et les clarifications de d9, ainsi que les confirmations des deux interfaces, ont été revues. Les deux constats moyens ont été corrigés sur accord de l’orchestrateur sans réduction du périmètre. La fraîcheur distante de sty-094 et l’activation complète restent des preuves futures, non des résultats de cette préparation.
  - Raison : Acceptation explicitement autorisée par l’orchestrateur après revue indépendante et corrections bornées. Couverture et dépendances passent, aucun constat élevé ou critique, schémas valides. Aucun commit de tests d’acceptation runtime n’est fourni ni revendiqué ; ce verdict autorise la construction, pas une livraison.
  - Décidé par : product
  - Verdict : acceptée
- **d16** · 2026-11-02 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque évolution d'interface de « Évolutions d'interface » est confirmée par le Developer, le UX designer, le PM et l'Architect, et chaque confirmation est enregistrée dans les décisions. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d17** · 2026-11-02 · Supplément compatible conversations approuvé : contracts/conversations-v2-completion-reports-v1.json, supplément 1.0.0 / évolution API 2.1.0, porté par sty-101. Trois lectures ajoutent l’histoire rechargeable, toutes les tentatives paginées sans plafond total de quatre et les deux rapports complets immuables. Les objets et mutations de conversations-v2.json restent gelés. La limite distincte de trois reprises automatiques de push main demeure. Les preuves lient intention, révision, checkId, arbres/méthode/exclusions et autorisation exacte ; le clone observé peut être un descendant prouvé du SHA publié, jamais une simple présence d’objet. Aucun consentement implicite ni réduction de req-101.
  - Raison : [déclaré] Autorisations explicites du product owner du 2026-11-02 sur la proposition corrigée puis sa pagination des tentatives. [document] req-101, adr-023, adr-024 et ck:2-architecture#2-3-conception-d-api-rest@a02aa42. Autorisation d’ajout borné après ready ; aucun objet historique ni statut modifié, aucun nouvel accord demandé. Canonique backend et bindings restent aux builders ; la continuation humaine et ses scénarios intégrés restent à prouver dans sty-102.
  - Décidé par : product
- **d18** · 2026-11-02 · Clarification étroite du stockage de CHECK complete : seuls les champs parsés et validés de son payload privé exact de rejeu peuvent être conservés chiffrés sous le CipherContext/AAD et le cycle de vie existants de l’intention. Cette donnée interne n’est ni message visible ni rapport. La projection des rapports est masquée avant stockage puis chiffrée ; aucun stdout/stderr brut, cache additionnel de résultat brut, log ou exposition API. L’admission du seul CHECK complete peut rejoindre la borne existante de 1 MiB de l’enveloppe entière, sans agrandissement général du journal. Le classement utilise les tuples originaux, jamais des chaînes masquées susceptibles de collision.
  - Raison : [document] adr-019 impose le masquage des messages de conversation ; adr-024 impose l’intention durable avant commande. [observé] agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/runtime/journal/RuntimeJournalService.java distingue déjà reserveCommand/privateMessage exact chiffré de visibleMessage masqué puis chiffré. Le reviewer indépendant confirme cette lecture étroite sans exception ADR nouvelle. La limite préexistante de réponse auxiliaire enrichie 1 MiB peut rendre indisponible un contrôle dont la requête entre dans 1 MiB : refus explicite sans merge/troncature, pas de hausse implicite. Preuves de rejeu exact, non-exposition, mauvais AAD, bornes et absence de mutation requises avant acceptation d’implémentation. La demande utilisateur de résolution de cette cohérence autorise cette clarification, pas une permission générale de conserver des sorties brutes.
  - Décidé par : architect
- **d19** · 2026-11-02 · Verdict indépendant du seul supplément conversations-v2-completion-reports-v1.json : acceptable pour binding, aucun constat élevé ou moyen restant après corrections. Découverte après reload et pagination de toutes les tentatives, deux rapports immuables complets, provenance, classement des seules erreurs de baseline, contenance égale/descendante prouvée, limites UTF-8 et payload privé de rejeu étroit ont été relus. Les deux derniers écarts sont corrigés : liens baseline/candidate liés exactement à leur opération/checkId/côté et capacité de projection définie sur la chaîne auxiliaire complète. Aucun verdict global de livraison de ftr-015, sty-101 ou req-101.
  - Raison : [observé] Reviewer indépendant /root/sty101_report_adversary : corrections finales confirmées, aucun high/medium restant. [mesure] OpenAPI 3.0.3 valide avec openapi-spec-validator 0.9.0 et références locales résolues ; 15 fixtures structurelles positives/négatives passent, dont tentative ordinal 5, pagination, liens/côtés, fermeture des objets et Operation historique non élargi. agf-method check de la feature : zéro erreur/avertissement, seule information KPI préexistante. SHA256 du supplément : 6917939451ecbb45c04427290a891398015e7463f800519cda602c03206bf3d6 ; contrat historique inchangé : 6ac18e294a4a914c685ab06b70e0cc1d2fbc6e557c3a5e9b6825fc8f8bee9841. Limite héritée explicitement conservée : Operation.cause est nullable mais son enum gelée omet null ; un exemple cause:null est refusé par le validateur strict. Ce défaut antérieur n’est ni corrigé ni masqué ici. Preuves locales : /tmp/agf-sty101-report-schema-validation.json et /tmp/agf-validate-report-supplement.py. Les invariants métier décrits et les bornes/pannes/auth/rejeu restent à prouver dans l’implémentation.
  - Décidé par : reviewer
- **d20** · 2026-11-02 · Erratum compatible autorisé de conversations-v2.json : ajouter uniquement JSON null à components.schemas.Operation.properties.cause.enum, en conservant nullable:true, toutes les chaînes existantes, les champs required et additionalProperties:false. Actualiser l’empreinte de base dans le supplément rapports. Cet erratum résout le blocage de validation des opérations completed/cause:null et de leur histoire rechargeable identifié dans d19 ; il ne change aucun payload fermé ni consentement. Le propriétaire backend applique la même correction à son canonique.
  - Raison : [déclaré] Autorisation explicite et reproduction indépendante du root reviewer : original refuse null/accepte consistency-failed/refuse invented-cause ; après ajout de null, null et la cause valide passent, la cause inventée reste refusée. [mesure] 22 fixtures passent avec OAS30Validator inchangé : deux cas rouges originaux conservés (completed/null et référence d’histoire), mêmes entrées vertes après correction, réponse GET Operation, dix causes existantes, cause inventée, champ supplémentaire, cause manquante et état non nullable. Diff structurel de la base prouvé égal au seul ajout de null ; base et supplément valides OpenAPI3.0.3. Preuves /tmp/agf-sty101-nullability-erratum-validation.json, /tmp/agf-validate-nullability-erratum.py et copie de la base originale /tmp/agf-sty101-nullability-original-base.json ; baseline 6aa16e1. Nouvelle empreinte de base 9a71d550bb0f28ad1d43b93e78eebf1cdef5a1bc9cf2f30190f6396bcc18bcef. Aucun contournement du validateur, fixture bloquée substituée ou cause fictive. Aucune acceptation runtime supplémentaire.
  - Décidé par : architect
- **d21** · 2026-11-02 · Découpage complémentaire borné autorisé : sty-107 porte la continuation normale du contexte fournisseur après revue, avec ou sans approbation, et dépend de sty-100. sty-102 dépend aussi de sty-107 pour ses échanges de résolution/correction, en conservant sty-101 ; sty-103 reste strictement la reprise après panne et ne change pas. La tranche couvre le comportement déjà exigé par req-088 et adr-020/021/024, sans modifier les requirements ni créer une politique de persistance. Les deux parcours normaux exigent une preuve réelle du harnais ; conservation de messages frontend ou mock insuffisants.
  - Raison : [déclaré] Mandat explicite du product owner du 2026-11-02 pour ajouter une story distincte dans ftr-015 déjà ready, plutôt que d’élargir sty-103. Cette neuvième tranche de comportement est l’exception bornée explicitement demandée au plafond indicatif de huit ; pas de refonte de la feature ni de nouvelle décision produit. [observé] Revue Architect puis owning breakdown/ticket : la revue retire actuellement la session active ; le contexte d’artefact versionné seul ne prouve pas la mémoire fournisseur. Reprise/réhydratation documentée admissible sur preuves, contexte vide substitué interdit ; aucun mécanisme de session particulier ni nouveau store autorisé. L’implémentation de sty-101 peut continuer indépendamment ; le raccordement humain complet de sty-102 attend les deux prérequis. Pas de code, provider turn ou activation dans cette préparation.
  - Décidé par : analyste
- **d22** · 2026-11-02 · Verdict indépendant du découpage complémentaire sty-107 : bon, aucun constat critique/élevé/moyen restant. La couverture de la continuité normale explicite de req-088 s’ajoute sans réécriture des requirements ; dépendance sty-100 → sty-107 et attente sty-101 + sty-107 → sty-102. La première tranche et les travaux indépendants existants restent inchangés. sty-103 conserve exclusivement ses critères de reprise après panne ; aucun scénario de correction/fusion de sty-102 n’est déclaré livré.
  - Raison : [observé] Relecture indépendante des critères et du delta de dépendances par continuation_ticket_review selon agf-ticket et les règles d’arbre agf-breakdown. Le seul constat moyen, prérequis manquant dans sty-102, a été corrigé et relu. [mesure] tickets status ne signale aucun problème de dépendances ; scripts ready de sty-107 passent. Préparation autorisée dans ftr-015#d21 au-delà du plafond indicatif ; aucune restructuration ou nouvelle persistance autorisée. Le verdict de préparation existant de la feature reste en vigueur ; ceci ne vaut pas acceptation d’implémentation.
  - Décidé par : reviewer
- **d23** · 2026-11-02 · Suppléments compatibles sty-107 gelés : conversations-v2-review-returns-v1.json ajoute le retour explicite de revue ; cli-continuity-control-v1.json fixe le protocole local signé du processus PID1 selon adr-027. Aucun objet Operation, Snapshot, Review ou Context existant n'est élargi ; /resumptions garde sa portée de récupération après panne. Le retour invalide durablement l'ancien accord avant écrivain, ne produit ni tour, ni commit, ni push ; après approbation, un prochain message ne reprend qu'après publication de branche prouvée. Révision opaque 1..128 et rejeu existant avant contrôles de fraîcheur, après autorisation courante.
  - Raison : [déclaré] Mandat explicite du product owner : figer les interfaces additives nécessaires par leur workflow après revue indépendante, sans nouvelle permission. [observé] Adversaire indépendant : verdict excellent, aucun constat restant après correction de la révision opaque et de la route interne plurielle ; clé technique volatile distincte du secret de pod, réponses authentifiées, clôture complète des descendants et délais absolus. [mesure] OpenAPI3.0.3 et JSON Schema2020-12 valides ; 22 fixtures positives/négatives passent dans /tmp/agf-sty107-interface-validation.json via /tmp/agf-validate-sty107-interfaces.py, incluant succès completed/cause:null à la route canonique, objet Operation fermé et contradictions de reçus refusées. Base SHA256 inchangée 9a71d550bb0f28ad1d43b93e78eebf1cdef5a1bc9cf2f30190f6396bcc18bcef. Cette validation structurelle ne prouve ni HTTP réel, ni courses de révocation, ni continuité fournisseur ; aucun appel fournisseur ni activation autorisé.
  - Décidé par : architecte et reviewer indépendant, mandat du product owner
- **d25** · 2026-11-02 · Interface de sty-102 gelée par l'exécution autonome sur délégation du product owner : binding public contracts/conversations-v2-resolution-v1.json (supplément 1.0.0 / évolution API 2.3.0, compatible, porté par sty-102, consommé par sty-103 et sty-105) et supplément interne contracts/git-auxiliary-resolution-1.2.0.yaml (additif à git-auxiliary 1.1.0, porté avec sty-103 pour ResumePayload.approvedMain optionnel, la provenance du consentement). Restitution intégrale des versions en conflit (base, main, conversation, proposed) et de la résolution proposée ; reçu enfant durable par cycle humain, listé par conversation ; chaque décision humaine crée une Operation enfant et ne réécrit jamais la racine ; retrait de la demande de fin distinct de la fermeture irréversible ; reprises automatiques distinctes des cycles humains sans plafond ; confirmation avec evidenceDigest. Hypothèses acceptées, étiquetées [hypothèse] : (1) aucune copie durable des textes du vault, lecture à la demande dans le pod ; (2) racine laissée waiting-user, non comptée comme non réglée ni active dès qu'elle porte un reçu, nouvelle fin admise après clôture des reçus ; (3) risque résiduel de l'evidenceDigest, preuve d'exactitude des preuves tenues par le client et non de lecture humaine ; (4) plafonds de 256 Kio par version, 1000 chemins par arrêt et morceaux de 128 Kio, 3 au plus ; (5) premier tour de résolution lancé par un message de l'utilisateur, sans nouvelle route ; (6) canal de lecture signé de l'auxiliaire hors séquence de commandes, avec anti-rejeu en mémoire et tolérance d'horloge de 30 s ; (7) sélecteur contract=1.2.0 des ordres internes, aucune énumération 1.1.0 étendue ; injection des versions dans le contexte du tour fournisseur en mémoire seulement. Reporté à sty-104 : la rétention du pod pendant l'attente humaine d'un arrêt de résolution, non étendue au-delà d'adr-024 (un pod détruit rend le reçu superseded, cause runtime-recovered). Le binding de l'implémentation, les libellés et états d'écran de sty-102 restent aux responsables backend, frontend et UX ; aucun statut ni aucune preuve de livraison n'en découle.
  - Raison : [déclaré] Le product owner d'agf-studio a délégué les décisions autonomes à cette exécution (instruction de l'orchestrateur, 2026-11-02) : cette décision est prise par l'exécution autonome, non par un humain, et aucun rôle n'y a participé. [document] Proposition de l'architecte relue trois fois par un reviewer indépendant, verdict final bon sans constat bloquant ; adr-004, adr-019, adr-024, adr-027 et ftr-015#d17 à d23 relus. [mesure] Les deux fichiers sont valides (OpenAPI 3.0.3 avec openapi-spec-validator 0.9.0, YAML) et leurs schémas passent des fixtures structurelles positives et négatives ; aucune preuve d'implémentation, de HTTP réel ni de courses terminales. La confirmation de chaque évolution d'interface par le Developer, l'UX designer, le PM et l'Architect reste à enregistrer à l'Accept, comme pour d10 et d11. Remplace ftr-015#d24, dont une coquille de rédaction (un nom de schéma erroné) ne se corrige plus que par remplacement.
  - Remplace : ftr-015#d24
  - Décidé par : exécution headless
_1 décision remplacée, voir l'historique._

## Questions ouvertes
