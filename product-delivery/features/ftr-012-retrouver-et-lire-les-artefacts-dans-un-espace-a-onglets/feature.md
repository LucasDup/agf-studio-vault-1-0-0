---
id: ftr-012
type: feature
title: Retrouver et lire les artefacts dans un espace à onglets
status: done
template_version: 1
slice: navigation
budget_days: null
opportunity: null
outcomes: []
depends_on: []
---

# ftr-012 · Retrouver et lire les artefacts dans un espace à onglets

## Pourquoi

Les membres de l'espace doivent pouvoir retrouver et comparer les artefacts sans attendre la conversation. La mission 01 du 2026-10-29 autorise une tranche indépendante de navigation [déclaré]. La liste et la lecture sont déjà exposées par le back end [observé] ; les interactions de conversation ne le sont pas.

## Résultat attendu

Un membre retrouve un artefact dans l'arbre ou par son titre ou son ID, le lit en rendu dans un onglet, en compare plusieurs et retrouve sa lecture après masquage, sans conversation nécessaire. Une démonstration sur le vault réel prouve le résultat ; aucun KPI chiffré n'est imposé.

## Solution

**Dans le périmètre**

- Arbre Méthode / Product Knowledge / Product Delivery, regroupement des artefacts et recherche locale sur titre ou ID.
- Lecture rendue, onglets uniques par espace et clé, adresses directes, précédent/suivant, fermeture et débordement des onglets.
- Masquage et restauration du panneau central, positions de lecture et isolation entre espaces.
- Aperçu conservé avec comptes et filtre par statut ; liste filtrée accessible au centre ; repositories sous Méthode, journal dans le contexte de l’artefact, historique dans la lecture ; aucun accès global Tous les artefacts ni journal.

**Exclu**

- Conversation, brouillons, références issues de conversation, invitations à reprendre une question, explications Méthode et relecture Git : restent dans ftr-011, sans suppression de leurs critères.
- Les trois entrées Méthode sont visibles avec l'indication « Explications à venir » ; aucune lecture des fichiers techniques ni fausse page explicative n'est livrée ici.
- Recherche dans le corps, édition, persistance après rechargement ou reconnexion, nouveau service serveur de recherche.

**Contraintes et pièges**

- Réutiliser les interfaces déjà consommées de liste, détail, aperçu et historique, sans évolution de leur contrat ; ne pas déduire une implémentation d'une déclaration OpenAPI.
- Conserver les comportements de req-015, req-016, req-017, req-018, req-030 et les contraintes de req-038. sc-004 reste une lecture rendue assainie.
- Les écrans sc-002, sc-003, sc-004 et sc-017 portent le détail UX. Une erreur ou un chargement ne se présente jamais comme un résultat vide.

## Évolutions d'interface

Aucune. Les interfaces artifact-list, artifact, vault-overview et artifact-history sont déjà consommées ; seuls leurs usages dans le front évoluent. La présence de key, type, title, status, family et sourcePath dans la liste suffit à cette tranche [observé]. Les besoins supplémentaires de conversation et de Méthode restent dans ftr-011.

## Terminé quand

1. L'arbre expose les trois sections et range les artefacts par leur dossier source, sans fichiers techniques inventés : req-076#ac1 « Les trois sections », req-076#ac2 « Replier puis déplier une section », req-076#ac3 « Ranger les artefacts par dossier source », req-076#ac4 « Distinguer attente, erreur et absence ».
2. La recherche trouve titre et ID, avec normalisation, classement et états distincts : req-077#ac1 « Trouver par fragment de titre », req-077#ac2 « Trouver par fragment d'ID », req-077#ac3 « Ne pas rechercher dans le corps », req-077#ac4 « Aucun résultat », req-077#ac5 « Recherche avec le panneau central masqué », req-077#ac6 « Normaliser et guider la saisie », req-077#ac7 « Classer les résultats », req-077#ac8 « Attendre et réessayer ».
3. Les ouvertures réutilisent la lecture rendue et ses adresses : req-086#ac1 « Ouvrir et réutiliser un onglet », req-086#ac2 « Lire le document rendu », req-086#ac3 « Suivre une adresse et revenir », req-086#ac4 « Traiter la cible absente ».
4. La gestion des onglets et du panneau conserve la lecture : req-086#ac5 « Fermer un onglet », req-086#ac6 « Accéder aux onglets qui débordent », req-087#ac1 « Masquer puis restaurer la lecture », req-087#ac2 « Donner priorité à la cible explicite », req-087#ac3 « Revalider la lecture restaurée », req-087#ac4 « Isoler les espaces », req-087#ac5 « Faire prévaloir la dernière lecture demandée », req-087#ac6 « Préserver la navigation après une lecture devenue obsolète ».

## Décisions

- **d1** · 2026-10-29 · [déclaré] Première tranche indépendante de ftr-011 : arbre et recherche (req-076, req-077 transférés), lecture à onglets (req-086) et restauration isolée (req-087). Méthode montre ses trois entrées et leur indisponibilité explicite ; ses explications, la conversation, les invitations et le diff cumulé restent dans ftr-011. Aucune évolution de contrat API.
  - Raison : Inspection du modèle de liste, des routes front et des contrôleurs liste, détail, aperçu et historique. Une déclaration de contrat ne prouve pas son implémentation. Les liens possèdent également un contrôleur existant ; aucun contrôleur de conversation n'a été trouvé. Le statut reste draft pour revue indépendante.
  - Décidé par : product manager, délégation du product owner
- **d2** · 2026-10-29 · [déclaré] Trois stories préparées en draft pour revue : sty-073 est la tranche verticale arbre/API/lecture/adresse et installe la coque avec les tokens existants ; sty-074 ajoute la recherche ; sty-075 termine fermeture, restauration et isolation, après les deux précédentes. Aucun parallélisme promis sur la coque partagée. La demande explicite de stories révisables autorise cette préparation avant validated ; elle ne confirme ni la revue indépendante ni le gate de découpage.
  - Raison : Le skill agf-breakdown requiert normalement validated avant écriture. La mission demande les brouillons pour revue et interdit de s'auto-confirmer : agf-ticket produit ces brouillons, la confirmation du découpage reste au reviewer. La story de recherche a neuf citations courtes, dont une intégration au même onglet, sans sous-projet distinct.
  - Décidé par : analyste, délégation du product owner
- **d3** · 2026-10-29 · Auto-contrôle du découpage : couverture et prérequis corrects après transfert de la preuve de recherche sous panneau masqué à sty-075. sty-074 compte huit critères et sty-075 huit ; leur ordre évite de dépendre d'un masquage non encore livré. req-077#ac5 ne présuppose plus de conversation ; le scénario original est préservé par req-079#ac9 dans ftr-011. La revue indépendante reste à exécuter.
  - Raison : Corrige le constat élevé de dépendance cachée et le constat moyen de taille de la story de recherche. Cette auto-vérification ne vaut pas verdict indépendant ni acceptation.
  - Décidé par : analyste
- **d4** · 2026-10-29 · Revue indépendante ID04 : résultat à corriger avant validated. La revue critique et la revue cas limites ont été exécutées sur la feature, ses quatre requirements, les trois stories et les écrans associés. Un constat de gravité moyenne reste ouvert : req-087#ac3/ac4 ne définissent pas la priorité entre deux réponses réussies de lectures successives du même artefact dans le même espace. Les gates de checklist ne sont pas confirmées.
  - Raison : [observé] studio-spec est done (Herdr, completion_seq 607), les 25 empreintes du rapport final sont stables. Les API liste/détail existent, la couverture par citations est 22/22 et les prérequis sont acycliques. Contre-exemple : R1 lit une ancienne version, une nouvelle restauration R2 affiche une version plus récente, puis R1 arrive en dernier. Ajouter le résultat attendu et sa preuve dans req-087 et sty-075, sans affaiblir les critères existants. Aucun test d'exécution ni verdict PM n'est déclaré.
  - Décidé par : reviewer
- **d5** · 2026-10-29 · Verdict global : excellent — revue indépendante ID08 : la correction de ID04-F1 passe la revue cas limites ; aucun constat restant n'empêche validated.
  - Raison : [document] Relecture ciblée des trois fichiers corrigés ; les 22 autres fichiers de la portée ID04 ont les mêmes empreintes. Critères antérieurs préservés, 24 critères de requirements couverts, dépendances acycliques. Revue critique et cas limites concluantes ; les réserves de d4 sont levées pour cette révision. Aucune certification d'exécution ni acceptation PM.
  - Décidé par : reviewer
- **d6** · 2026-10-29 · The feature checklist passes.
  - Raison : [document] Revues indépendantes ID04 et ID08, correction07 stable, aucun constat bloquant restant ; confirmation de spécification uniquement, sans tests exécutés ni verdict PM.
  - Décidé par : reviewer
- **d7** · 2026-10-29 · Every requirement that names this feature in its `features` passes the requirement checklist.
  - Raison : [document] Les quatre requirements ont été relus dans ID04, sans changement pour req-076/077/086 ; req-087 a été revalidé dans ID08 et F1 est clos.
  - Décidé par : reviewer
- **d8** · 2026-10-29 · The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions.
  - Raison : [document] Revues indépendantes ID04 et ID08, correction07 stable, aucun constat bloquant restant ; confirmation de spécification uniquement, sans tests exécutés ni verdict PM.
  - Décidé par : reviewer
- **d9** · 2026-10-29 · Passage au statut validated confirmé : La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d10** · 2026-10-29 · The breakdown workflow has cut the feature's stories.
  - Raison : [document] Revue indépendante du découpage ID08 après validated : couverture 24/24, premier parcours vertical sty-073, recherche sty-074, restauration sty-075, prérequis réels et acycliques. Aucun comportement retiré. Les dix critères de sty-075 sont admis comme exception ciblée à la taille conseillée : deux frontières de sûreté du même état de lecture, sans nouveau périmètre. Les démonstrations intégrées restent à exécuter ; aucune acceptation PM.
  - Décidé par : reviewer
- **d11** · 2026-10-29 · Acceptation PM pour développement de la tranche navigation. Toutes les décisions enregistrées depuis validated ont été relues : ftr-012#d10 confirme le découpage indépendant et motive le maintien des dix critères de sty-075 ; cette exception ciblée est acceptée sans changement de périmètre. Le parcours vertical sty-073, la recherche sty-074 puis la restauration sty-075 répondent au résultat autorisé. Les verdicts indépendants ID04/ID08, dont la résolution de F1, restent les preuves de revue ; aucune nouvelle revue indépendante n'est attribuée au PM.
  - Raison : [déclaré] Délégation de la mission 10. Verdict global : excellent pour la préparation au développement. Dimensions : valeur et périmètre solides ; couverture 24/24 solide ; prérequis et vérification corrects ; interfaces sans évolution, donc confirmations de changement sans objet. Aucun constat substantiel restant après ID08. Le point post-validation d10 est compatible avec les critères et les trois stories ; les décisions antérieures sont conservées. Les comptes, le filtre, la lecture rendue et les accès existants restent requis. ftr-011, la conversation, les explications Méthode, le diff Git et la refonte future de l'accueil restent hors de cette acceptation. Aucun test d'exécution ni commit de tests d'acceptation validé n'est déclaré : il s'agit d'accepter la spécification pour le build, pas le produit livré.
  - Décidé par : product manager, délégation du product owner
  - Verdict : acceptée
- **d12** · 2026-10-29 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par product manager, délégation du product owner
  - Décidé par : product manager, délégation du product owner
- **d13** · 2026-10-29 · Repositories liés se trouve sous Méthode. Aucun accès global « Tous les artefacts » ni Journal des décisions n'est affiché. Le journal est ouvert depuis la lecture de l'artefact qui porte des entrées, courantes ou historiques ; le client filtre le journal existant par Entry.origin égal à sa clé canonique, en conservant les sources et raisons historiques. Une erreur du journal reste une erreur, jamais la preuve qu'il n'existe aucune entrée. Comptes et filtre de statut de l'aperçu ouvrent toujours la liste filtrée au centre ; arbre, recherche et trois panneaux restent inchangés.
  - Raison : Correction utilisateur après démarrage. req-076#ac5 est rattaché à sty-073 ; les stories restent in-progress, aucune nouvelle acceptation indépendante prétendue.
  - Décidé par : product manager, délégation du product owner
- **d14** · 2026-10-29 · [déclaré] Les artefacts dont le type installé porte id_rule=living (architecture, design, experience, prd, product-glossary) sont des feuilles directement sous leur racine Product Knowledge ou Product Delivery déterminée par sourcePath, sans groupe de type ni dossier intermédiaire propre à ces feuilles. Leur libellé conserve la casse du nom de fichier source : ARCHITECTURE, DESIGN, EXPERIENCE, PRD, PRODUCT-GLOSSARY dans ce vault. Il ne se déduit pas en mettant la clé canonique en minuscules. Un type non living garde son regroupement par type et dossiers, même s’il ne contient qu’un artefact. Aucun fichier n’est déplacé ou renommé et aucune clé canonique ne change. Le corps Markdown rendu occupe la largeur réellement disponible dans le panneau de lecture, après ses espacements et la place des liens et du graphe associés. La limite de 72 caractères ne s’applique plus à ce lecteur ; élargir seulement sa coque en gardant le corps étroit ne satisfait pas cette direction. Les liens associés et le graphe restent accessibles et conservent leur rôle. req-076#ac3 est précisé dans la story existante sty-073 qui le cite déjà ; aucun ticket nouveau, aucune transition ni acceptation supplémentaire.
  - Raison : Direction explicite du product owner, complément de mission 24 ; frontend28 réalise cet ajustement après frontend25. Supplante seulement le regroupement générique des types living et la restriction 72 caractères du lecteur courant, sans nouvelle fonctionnalité ni modification des décisions de collaboration.
  - Décidé par : UX designer et produit, instruction du product owner
- **d15** · 2026-11-01 · Passage au statut done confirmé : Chaque décision qui vaut pour tout le produit a été reportée dans les décisions permanentes du PRD ou dans l'architecture comme ADR, en citant cette feature.
  - Raison : confirmé par product owner d'agf-studio (d13 et d14 portées par experience#d26, experience#d27, DESIGN.md cp9 et cp31 ; clôture confirmée le 2026-11-01)
  - Décidé par : product owner d'agf-studio (d13 et d14 portées par experience#d26, experience#d27, DESIGN.md cp9 et cp31 ; clôture confirmée le 2026-11-01)
