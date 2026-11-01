---
id: sty-093
type: story
title: "Une fusion distante se voit dans la progression en moins de soixante secondes"
status: draft
template_version: 4
requirements: [req-047]
depends_on: [sty-039, sty-042, sty-092, sty-094]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-093 · Une fusion distante se voit dans la progression en moins de soixante secondes

## Description

Un membre déjà sur l'espace voit les artefacts fusionnés depuis un autre poste dans la progression grâce à l'intégration du clone de lecture synchronisé et de la relecture du front.

## Critères d'acceptation

- `req-047#ac7` — La progression suit les fusions

1. **La minute est mesurée sur un vrai remote** (`sty-093#c1`)
   **Étant donné** deux clones indépendants d'un remote de test, l'espace avec un jeton du vault et un membre qui lit déjà sa progression
   **Quand** une capability active est fusionnée et poussée depuis le second clone, juste après les tours précédents de relecture
   **Alors** la ligne capability du membre la compte au plus 60 secondes après le push réussi sans action manuelle
   **Et** le rapport donne les instants du push et de l'affichage, avec les intervalles configurés et les durées de lecture
2. **Une panne ne fabrique aucun état complet** (`sty-093#c2`)
   **Étant donné** une progression déjà affichée
   **Quand** sa lecture devient impossible après une fusion
   **Alors** l'indisponibilité remplace les comptes conformément au contrat
   **Et** après rétablissement la progression retrouve les vrais comptes sans recharger toute l'application

## Limites

- La preuve ne peut pas remplacer le remote par une réponse HTTP simulée ni modifier seulement le clone local.
- La somme des intervalles de 30 secondes n'est pas une preuve : admission, lecture et affichage font partie des 60 secondes observées.
- Sans jeton du vault, aucun accès distant ni activation du profil complet ne sont ajoutés.

## Références

- ftr-015 — fondation de la relecture distante, préalable à cette intégration
- adr-023 — verrou propre du clone et avance rapide seuls
- adr-025 — activation du profil complet distincte de la marche locale actuelle
- ftr-027 — interface space-progress (`space-progress.yaml`), opération getSpaceProgress
- `agf-studio-back:ci/unit` — les tests du runner n'ont pas Docker ; la preuve distante se lance séparément sur la pile contrôlée
- `agf-studio-front:ci/unit` — les réponses simulées de cette suite ne constituent pas la preuve distante

## Décisions

- **d1** · 2026-11-01 · Le prérequis de relecture distante est désormais sty-094, enabler partagé approuvé par l’orchestrateur pour ftr-015 et ftr-027 ; son ID est ajouté à depends_on. Il reste draft et ne constitue pas une preuve de fraîcheur. [déclaré]
  - Raison : Le ticket possède le vrai clone distant, son avance rapide sous verrou propre et ses preuves de panne ; sty-093 garde la mesure complète navigateur de 60 secondes.
  - Décidé par : exécution headless

## Questions ouvertes
