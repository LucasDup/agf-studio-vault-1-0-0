---
id: sty-076
type: story
title: Lire les invitations et ouvrir leur question dans son état actuel
status: done
template_version: 4
requirements: [req-082]
depends_on: [sty-075]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-076 · Lire les invitations et ouvrir leur question dans son état actuel

## Description

Livrer au product owner le parcours vertical minimal de reprise : lecture structurée, invitation sur l’accueil et question actuelle visible dans l’onglet d’artefact, sans conversation.

## Travaux requis

Le builder introduit AgfMethodProcessLimiter selon adr-015 pour tous les appels CLI de la méthode de l’instance serveur, y compris les adapters existants. Il adopte la matrice 0.11.0 des types à questions avant toute lecture d’entrées. Les executors actuels ne prouvent pas ce plafond global.

Le builder remplace la validation générale des préfixes par les motifs connus d’adr-015 dans le validateur partagé et les paramètres de clé OpenAPI de getArtifact, getArtifactLinks, getArtifactGraph, getArtifactHistory et getArtifactDiff, ainsi que dans le nouveau getArtifactQuestion. Le backend 00ede80 accepte déjà les capabilities et écrans mais tolère encore des préfixes inconnus. Aucun alias historique supplémentaire n’est autorisé ; une forme valide mais absente reste introuvable. Cette obligation supplémentaire ne remet pas en cause la revue 16 de la correction positive cap/sc.

## Critères d'acceptation

- req-082#ac1 — Reprendre une question ouverte.
- req-082#ac2 — Ouvrir avant d’interagir.
- req-082#ac3 — Ne pas confondre questions et activation.
- req-082#ac4 — Question résolue depuis l’affichage de l’invitation, y compris archivée.
- req-082#ac5 — Choisir trois invitations au plus.
- req-082#ac6 — Distinguer aucune question et indisponibilité.

1. **Lecture structurée complète** (`sty-076#c1`)
   **Étant donné** un vault mêlant les 13 types à questions de méthode 0.11.0 et les quatre types connus sans questions, avec égalités de tri et copies historiques
   **Quand** les invitations sont demandées puis une ancienne invitation est ouverte
   **Alors** le contrat retourne l’ordre déterministe sans doublon ni copie historique ouverte, puis la question canonique et son état actuel
   **Et** seules les clés de types à questions déclenchent entries list ; une résolution sur un artefact existant sans questions donne question-not-found sans commande non supportée
   **Et** un vault sans question éligible donne une liste vide ; 501 clés totales, un type inconnu, un registre divergent, une entrée courante malformée, une erreur sur une lecture éligible ou une incohérence de localisation donne l’erreur prévue sans résultat partiel ni erreur ignorée.

2. **Réponses dépassées et clés courantes** (`sty-076#c2`)
   **Étant donné** une invitation visant une capability ou un écran et une résolution retardée
   **Quand** l’utilisateur ouvre une autre question ou change d’espace avant la réponse
   **Alors** la réponse dépassée ne déplace pas son onglet actif ni son focus
   **Et** le validateur partagé et les schémas OpenAPI reconnaissent exactement les motifs installés : capability nommée, écran, type numéroté connu et document vivant ; une option, un chemin ou zzz-001 (exemple de préfixe inconnu) est refusé avec 400 avant tout processus sur chacune des lectures concernées
   **Et** une clé de type connu absente donne 404, distinct d’une syntaxe invalide.

3. **Mutualisation d’un même vault** (`sty-076#c3`)
   **Étant donné** plusieurs requêtes simultanées de reprise sur le même vault
   **Quand** elles arrivent avant la fin de la première lecture
   **Alors** une seule agrégation et un seul inventaire sont exécutés, les clients partagent résultat et échéance initiale, sans cache après la fin
   **Et** le dix-septième client est refusé ; la déconnexion d’un seul client laisse les autres poursuivre, celle du dernier annule les lectures et récolte les enfants.

4. **Saturation partagée sans attente circulaire** (`sty-076#c4`)
   **Étant donné** quatre vaults en agrégation simultanée et des appels CLI existants de liens ou repositories, puis une saturation de la file et de l’admission
   **Quand** des lectures sont retardées, échouent ou atteignent leur échéance
   **Alors** quatre processus CLI au plus sont actifs dans toute l’instance, la file ne dépasse pas seize et aucune coordination n’occupe une place feuille en attendant ses enfants
   **Et** les enfants progressent sous charge non saturée ; au-delà de huit agrégations distinctes ou de la capacité de file, l’admission est refusée sans travail caché
   **Et** chaque réponse de reprise respecte les dix secondes depuis son arrivée, nettoyage compris ; annulation et expiration retirent les tâches en file, terminent et récoltent les enfants avant de libérer leurs places, sans processus orphelin au scénario nominal de nettoyage
   **Et** une récolte système retardée garde sa place en quarantaine sans dépasser le plafond ; les comptes restent une requête indépendante et aucune liste partielle n’est servie.

## Limites

- Aucune modification des critères acceptés de navigation, aucun envoi de message ni activation de capability.
- Les comptes et leur filtre restent indépendants ; les tuiles de groupe ne deviennent pas des filtres.
- Les trois ADR ont passé leur revue indépendante et leur acceptation en mission 21. Le démarrage de la story dépend de sty-075 ; les contrôles ci-dessus restent à exécuter sur l’implémentation et ne sont pas réputés passés par la revue documentaire.
- La cible de demande libre et ses raccourcis reste dans ftr-011, sans composant interactif factice.

## Références

- sc-002, design#cp15, sc-017, req-087 ; adr-004, adr-015, adr-015 et adr-008 acceptés.
- Interface vault-overview (`vault-overview.yaml`) — getVaultResumption ; interface artifact (même fichier) — getArtifactQuestion, GET /api/v1/vaults/{vault}/questions/{questionId}?artifactKey={key}.
- `agf-studio-back:contracts/openapi.yaml` — contrat courant auquel intégrer les seuls ajouts.
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/GetVaultOverviewService.java` — comptes actuels sans questions.
- `agf-studio-front:src/app/artifacts/` — lecture et aperçu existants, intégration après ftr-012.

## Décisions

- **d1** · 2026-10-29 · Mission 19 conserve une story verticale avec six citations de req-082 et quatre contrôles locaux. Les contrôles locaux couvrent les types éligibles, les clés et réponses dépassées, la mutualisation d’un vault et la saturation entre vaults. Ce total de dix est retenu pour garder ensemble les preuves des invariants communs au parcours minimal, sans nouvelle fonctionnalité.
  - Raison : Les constats F1 à F4 demandent des preuves croisées sur le même contrat et le même limiteur. La mesure CLI de revue 17 n’est pas une preuve d’exécution de cette story ; ces contrôles et leur appréciation restent à la relecture puis à la réalisation.
  - Décidé par : business analyst, délégation du product owner
- **d2** · 2026-10-29 · Verdict global : bon. Revue indépendante mission 21 : structure et références solides, contenu et périmètre corrects, critères vérifiables par un tiers. La story verticale reste une seule livraison de reprise ; les dix vérifications motivées par d1 sont retenues, sans fonctionnalité supplémentaire.
  - Raison : Six critères cités et quatre contrôles locaux couvrent éligibilité, erreurs, clés, réponses dépassées, mutualisation et saturation. Les réparations F1 à F4 sont spécifiées ; le limiteur et la validation stricte restent à implémenter. Dépendance sty-075 conservée ; aucun test runtime ni statut done n’est revendiqué. Les portes de feature et PM doivent précéder ready.
  - Décidé par : reviewer
- **d3** · 2026-10-29 · Passage au statut ready confirmé pour les stories de ftr-013 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d4** · 2026-11-01 · Preuves et exceptions pour le passage à done. [observé] c1 à c4 : rapports 32r (vérification), 36b (plafond de quatre processus CLI partagé avec les contrôles de workflow, tests HTTP des deux lectures et du contrat OpenAPI, cas limites du lecteur), 36f (réponse dépassée côté front), 24 tour 2, revue indépendante 03p (mutations détectées, fusion acceptée) et durcissement 37b (constante unique, active() atomique, libération du permis après échec, réveil d'une feuille en attente de permis), suite du back à 665 tests verts sur 92fdb74. Exceptions acceptées [déclaré] : les charges réelles de processus et de déconnexion sur un vrai serveur restent optionnelles et ne sont pas faites ; la route question valide la clé avant de lire le vault, ce qui est une note de cohérence et non un écart de critère ; hors quarantaine, le plafond est strict, et sur process-cleanup-unconfirmed il est documenté au mieux (Javadoc de AgfMethodProcessLimiter).
  - Raison : Cette décision enregistre les preuves et les exceptions demandées par la confirmation du passage à done.
  - Décidé par : analyst
- **d5** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (mandat du product owner, après revues 03p et 37b)
  - Décidé par : analyst (mandat du product owner, après revues 03p et 37b)
