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
- La correction des clés de la méthode courante, portée par back12, est un préalable réel : cap-administration et sc-002 doivent être lisibles comme les autres artefacts. adr-074 est proposé pour rendre la règle cohérente avec ces formes.
- Les API actuelles ne fournissent pas les invitations. Aucun parsing Markdown côté front ni faux champ de conversation ne supplée le contrat manquant.
- Les comptes et filtres de req-030 restent utilisables si la reprise échoue. Les groupes de statuts ne deviennent pas des filtres implicites.
- Les contrats et décisions proposés demandent une revue indépendante avant acceptation et construction. Le code reste hors de cette mission.

## Évolutions d'interface

Ajouts compatibles aux interfaces déjà déclarées ; seuls les nouveaux chemins sont décrits. Les opérations existantes restent inchangées.

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| vault-overview | vault-overview.yaml | compatible | sty-076 |
| artifact | vault-overview.yaml | compatible | sty-076 |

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

## Questions ouvertes

- **q1** · 2026-10-29 · open · Avant acceptation du contrat, confirmer par revue d’architecture le traitement des écarts HTTP explicités dans ftr-013#d2 (délai global proposé de 10 secondes, identifiants fonctionnels, troisième niveau de collection pour les questions) : porter une exception proposée et sa référence dans la table des standards après coordination de ARCHITECTURE.md, ou adapter les chemins et le mode de lecture. Le budget et les sorties proposés sont concrets ; aucun de ces écarts n’est déclaré accepté par l’auteur.
  - Posée par : architecte
  - Responsable : architecte et reviewer indépendant
  - Bloquante : oui
