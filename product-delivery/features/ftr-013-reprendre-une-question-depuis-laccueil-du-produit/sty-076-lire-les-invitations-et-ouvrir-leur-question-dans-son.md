---
id: sty-076
type: story
title: Lire les invitations et ouvrir leur question dans son état actuel
status: draft
template_version: 4
requirements: [req-082]
depends_on: [sty-075]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-076 · Lire les invitations et ouvrir leur question dans son état actuel

## Description

Livrer au product owner le parcours vertical minimal de reprise : lecture structurée, invitation sur l’accueil et question actuelle visible dans l’onglet d’artefact, sans conversation.

## Critères d'acceptation

- req-082#ac1 — Reprendre une question ouverte.
- req-082#ac2 — Ouvrir avant d’interagir.
- req-082#ac3 — Ne pas confondre questions et activation.
- req-082#ac4 — Question résolue depuis l’affichage de l’invitation, y compris archivée.
- req-082#ac5 — Choisir trois invitations au plus.
- req-082#ac6 — Distinguer aucune question et indisponibilité.

1. **Lecture structurée complète** (`sty-076#c1`)
   **Étant donné** des questions bloquantes et non bloquantes de même date, plusieurs questions par artefact et des copies historiques
   **Quand** les invitations sont demandées puis une ancienne invitation est ouverte
   **Alors** le contrat retourne l’ordre déterministe sans doublon ni copie historique ouverte, puis la question canonique et son état actuel
   **Et** une limite de lecture, une incohérence de localisation ou une erreur retourne l’erreur typée prévue sans résultat partiel.

2. **Réponses dépassées et clés courantes** (`sty-076#c2`)
   **Étant donné** une invitation visant une capability ou un écran et une résolution retardée
   **Quand** l’utilisateur ouvre une autre question ou change d’espace avant la réponse
   **Alors** la réponse dépassée ne déplace pas son onglet actif ni son focus
   **Et** les formes cap-administration et sc-002 sont traitées comme les autres clés valides, tandis qu’une option, un chemin ou un préfixe inconnu est refusé avant tout processus.

## Limites

- Aucune modification des critères acceptés de navigation, aucun envoi de message ni activation de capability.
- Les comptes et leur filtre restent indépendants ; les tuiles de groupe ne deviennent pas des filtres.
- La correction courante back12 et la revue des propositions d’architecture précèdent la construction ; cette story reste draft jusqu’aux gates.
- La cible de demande libre et ses raccourcis reste dans ftr-011, sans composant interactif factice.

## Références

- sc-002, design#cp15, sc-017, req-087 ; adr-058, adr-074 et adr-075 proposés.
- ftr-013 : `contracts/vault-overview.yaml`, opérations getVaultResumption et getArtifactQuestion.
- `agf-studio-back:contracts/openapi.yaml` — contrat courant auquel intégrer les seuls ajouts.
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/GetVaultOverviewService.java` — comptes actuels sans questions.
- `agf-studio-front:src/app/artifacts/` — lecture et aperçu existants, intégration après ftr-012.
