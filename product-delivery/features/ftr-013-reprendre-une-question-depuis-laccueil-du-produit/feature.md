---
id: ftr-013
type: feature
title: Reprendre une question depuis l’accueil du produit
status: draft
template_version: 7
slice: reprise
kpis: []
depends_on: [ftr-012]
---

# ftr-013 · Reprendre une question depuis l’accueil du produit

## Pourquoi

Le product owner veut un accueil qui invite à poursuivre un travail concret [déclaré] (mission 11, référence photographique et experience#d20). Les comptes existants décrivent des volumes ; ils ne disent pas quelle question reprendre. Ce petit incrément réutilise la navigation de ftr-012 sans attendre la conversation de ftr-011.

## Résultat attendu

Depuis l’accueil, le product owner identifie une question à poursuivre et ouvre l’artefact avec son état actuel visible, sans envoyer de message.

La démonstration de ce parcours suffit ; aucune cible chiffrée de productivité n’est inventée.

## Périmètre

**Dans le périmètre**

- Identité du produit, invitation principale et au plus deux invitations secondaires selon req-082, puis comptes existants et filtre par statut.
- Lecture structurée des questions et résolution de la référence sélectionnée, y compris quand la question a quitté le document courant pour son historique.
- États indépendants de chargement, absence réelle de questions, indisponibilité et question devenue close.

**Hors périmètre**

- Conversation, demande libre, raccourcis de rédaction, notifications personnelles et attribution d’une attente : cible ultérieure de ftr-011.
- Pourcentage d’avancement produit, coûts, jetons, séries temporelles ou gamification sans données dédiées.
- Réécriture du contenu accepté de ftr-012 ou activation automatique d’une capability.

**Contraintes**

- Les six critères de req-082 sont transférés ensemble de ftr-011, sans suppression. req-078 et req-080 gardent leurs preuves d’intégration ultérieure dans ftr-011.
- La compatibilité cap-* et sc-* est implémentée dans le backend intégré 00ede80 et a passé la revue 16 dans son périmètre. sty-076 doit maintenant adopter la validation stricte d’adr-074 : remplacer la branche générale de trois lettres du validateur partagé et des schémas OpenAPI par les seuls motifs installés, sans régression des clés connues. Ce changement supplémentaire n’est pas déclaré réalisé par back12.
- L’éligibilité de lecture est la matrice QUESTION_TYPES de méthode 0.11.0, portée par adr-075 : plafond de 500 clés totales avant filtrage, puis lectures des seuls types à questions. Le limiteur partagé AgfMethodProcessLimiter et ses preuves de saturation sont des travaux explicites de sty-076, pas une propriété supposée des executors actuels.
- Les deux lectures locales suivent l’exception proposée adr-076. La route de question aplatie et le choix local synchrone répondent à q1 ; l’acceptation indépendante des trois ADR reste requise.
- Les API actuelles ne fournissent pas les invitations. Aucun parsing Markdown côté front ni faux champ de conversation ne supplée le contrat manquant.
- Les comptes et filtres de req-030 restent utilisables si la reprise échoue. Les groupes de statuts ne deviennent pas des filtres implicites.
- Les contrats et décisions proposés demandent une revue indépendante avant acceptation et construction. Le code reste hors de cette mission.

## Évolutions d'interface

Les deux nouvelles opérations sont décrites par le contrat partiel. La validation partagée des clés des cinq lectures existantes doit aussi être alignée selon adr-074 par sty-076 ; la table référence leur source intégrée, sans en recopier les corps. Les clés de types connus et les succès existants sont préservés ; les formes arbitraires auparavant tolérées, telles qu’un préfixe non enregistré, deviennent explicitement invalides (400 avant processus). Aucun autre comportement de ces opérations n’est changé.

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| vault-overview | vault-overview.yaml | compatible | sty-076 |
| artifact | vault-overview.yaml, agf-studio-back:contracts/openapi.yaml | compatible | sty-076 |
| artifact-links | agf-studio-back:contracts/openapi.yaml | compatible | sty-076 |
| artifact-history | agf-studio-back:contracts/openapi.yaml | compatible | sty-076 |
| artifact-graph | agf-studio-back:contracts/openapi.yaml | compatible | sty-076 |
| artifact-diff | agf-studio-back:contracts/openapi.yaml | compatible | sty-076 |

## Terminé quand

1. L’accueil montre la bonne invitation principale, au plus deux suivantes et aucune répétition d’artefact : req-082#ac1 « Reprendre une question ouverte », req-082#ac5 « Choisir trois invitations au plus ».
2. Une invitation ouvre l’onglet central et la question visible sans envoyer de message ni activer la capability : req-082#ac2 « Ouvrir avant d'interagir », req-082#ac3 « Ne pas confondre questions et activation ».
3. Une ancienne invitation montre l’état réel d’une question répondue, abandonnée ou déplacée, même archivée : req-082#ac4 « Question résolue depuis l'affichage de l'invitation ».
4. Une lecture incomplète ne devient ni une liste partielle présentée comme complète ni zéro question ; Réessayer laisse les comptes accessibles : req-082#ac6 « Distinguer aucune question et indisponibilité ».

## Décisions

- **d1** · 2026-10-29 · [déclaré] La tranche reprend tous les critères de req-082 dans sty-076, parcours vertical unique back et front. Dépendance réelle à ftr-012 et à la correction back12 des formes de clé ; aucune dépendance à la conversation. Les propriétaires UX, analyste, PM et architecte ont rédigé leurs parties dans cette session ; ce constat ne vaut ni revue indépendante ni acceptation pour construire.
  - Raison : Le résultat doit être démontrable seul. Les contrats s’appuient sur les commandes vérifiées, et non sur une API de questions déjà supposée disponible. Statuts draft/proposed jusqu’à la revue demandée.
  - Décidé par : product manager, délégation du product owner
- **d2** · 2026-10-29 · [document] Contrat proposé : getVaultResumption et getArtifactQuestion, avec budget total de 10 secondes, au plus 500 clés et 4 lectures concurrentes dans le pool global. Les conventions HTTP du produit sont conservées. La section ck:2-architecture#2-3-conception-d-api-rest@a02aa42 a été relue : elle demande notamment moins d’une seconde, des UUID et deux niveaux de collections. Le contrat proposé ne prétend pas respecter ces trois points ; les identifiants fonctionnels sont déjà suivis par architecture#q19. La revue d’architecture doit trancher leur application à ces nouveaux chemins avant acceptation, avec une exception explicite ou une adaptation du contrat.
  - Raison : Rendre la proposition et ses limites inspectables sans élargir cette mission à la refonte HTTP ou absorber les modifications préexistantes de ARCHITECTURE.md. Les budgets garantissent une exécution bornée, pas une mesure de performance déjà obtenue sur 342 artefacts.
  - Décidé par : architecte
- **d3** · 2026-10-29 · [déclaré] Mission 19 : les choix recommandés par la revue 17 sont retenus sur délégation du product owner. La résolution devient GET /api/v1/vaults/{vault}/questions/{questionId}?artifactKey={key}. adr-076 propose l’exception limitée aux identifiants fonctionnels et aux dix secondes synchrones des deux lectures locales ; aucune autre route ou dérogation n’est certifiée. La référence au standard est ajoutée à ARCHITECTURE.md sans intégrer ses changements antérieurs dans cette sauvegarde. q1 reçoit ainsi une réponse concrète, mais l’exception et les ADR074/075 attendent une relecture indépendante et leur acceptation.
  - Raison : F3 : supprimer le troisième niveau de collection sans registre UUID ni sous-système de tâches pour cet incrément. La revue avant partage ou le 2026-11-15 et les risques/parades sont explicites. Il s’agit d’un choix d’auteur autorisé, pas d’un verdict de reviewer.
  - Décidé par : architecte, délégation du product owner
- **d4** · 2026-10-29 · [déclaré] Corrections F1/F2/F4 : matrice QUESTION_TYPES de méthode 0.11.0, 500 clés totales puis lectures éligibles ; AgfMethodProcessLimiter à introduire pour tous les appels CLI de l’instance, quatre enfants, file seize, coordination hors feuilles et échéance absolue. sty-076 doit aussi aligner le validateur partagé et les cinq lectures OpenAPI existantes sur les seuls types connus. La revue 16 a validé la compatibilité positive cap/sc sur 00ede80 ; elle n’a pas prétendu livrer cette validation stricte supplémentaire.
  - Raison : Les formes connues gardent leurs résultats ; les préfixes arbitraires tolérés par l’ancien motif deviennent 400 avant processus. Aucun alias historique supplémentaire n’est justifié par les preuves lues. Ce resserrement de l’espace syntaxique est une obligation explicite à contrôler, sans prétendre que l’implémentation existe. Les interfaces sont dites compatibles pour les artefacts enregistrés, pas pour les entrées invalides auparavant tolérées.
  - Décidé par : product manager et architecte, délégation du product owner

## Questions ouvertes
