---
id: sty-095
type: story
title: "Le contrat signé valide les opérations métier de l’auxiliaire et sa fermeture gardée"
status: done
template_version: 1
requirements: []
depends_on: [sty-090]
role: builder
repositories: [agf-studio-back]
---

# sty-095 · Le contrat signé valide les opérations métier de l’auxiliaire et sa fermeture gardée

## Description

Cette story de livraison applique le contrat interne métier, nécessaire aux consommateurs runtime sans prétendre exécuter leurs effets Git.

## Critères d'acceptation

1. **Payloads fermés** (`sty-095#c1`)
   **Étant donné** chaque opération et ses variantes décrites par le contrat
   **Quand** un producteur émet une commande et le consommateur valide sa réponse
   **Alors** les formes valides concordent, et champ inconnu, variante invalide ou résultat incompatible sont refusés avant effet

2. **Fermeture nouvelle explicite** (`sty-095#c2`)
   **Étant donné** le protocole livré ne connaît pas encore close
   **Quand** la version métier est appliquée
   **Alors** producteur, consommateur et validation reconnaissent close avec ses gardes, et un handler absent demeure refusé

3. **Compatibilité vérifiée** (`sty-095#c3`)
   **Étant donné** les vecteurs et tests signés de sty-090
   **Quand** les schémas métier sont intégrés
   **Alors** les garanties HMAC, anti-rejeu, clôture et reprise restent prouvées, sans listener métier simulé annoncé livré

4. **Contrat exécutable** (`sty-095#c4`)
   **Étant donné** les fichiers appliqués au repository
   **Quand** le contrôle de contrat et les tests de cas limites sont lancés
   **Alors** ils valident chaque opération, les deux variantes check et les refus sans activer le runtime

## À préserver

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — `git-auxiliary#executeGitCommand`
- adr-024, adr-025
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/auxiliary/protocol/AuxiliaryProtocol.java — enveloppe livrée

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Payloads fermés et close explicitement absent du protocole livré ; tests croisés des opérations, anti-rejeu et clôture maintenus ; dépendance réelle sty-090.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-02 · Verdict global : excellent — sty-095 est vérifiée et intégrée localement dans agf-studio-back@39643dc. [observé] c1 : producteur et consommateur appliquent les formes fermées et refusent les résultats incompatibles ; les effets distants non prouvés restent inconnus, les noms de repositories sont corrélés exactement et les refs Git invalides n’atteignent pas un handler. c2 : close est reconnu et son handler absent reste refusé. c3 : les garanties de signature, anti-rejeu, clôture et reprise sont conservées. c4 : toutes les opérations et les deux variantes check sont contrôlées sans activation du runtime. [mesure] 607 assertions indépendantes sur le candidat a189d23, puis 369 tests combinés dans 21 classes sans échec, erreur ni test ignoré et packaging réussi sur le commit intégré.
  - Raison : Revue finale indépendante après les trois corrections contradictoires ; comparaison des contrats acceptés et tests de frontières signées. L’orchestrateur a accepté le candidat et autorisé l’intégration locale et la clôture. Preuves : /private/tmp/agf-protocol-final-review/results.txt ; /tmp/agf-protocol-combined-tests/summary.json ; /tmp/agf-protocol-combined-build.log. Aucun handler Git, image Docker ni profil complet n’est déclaré livré par cette story.
  - Décidé par : reviewer
- **d4** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
