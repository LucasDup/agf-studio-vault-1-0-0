---
id: sty-097
type: story
title: "L’image auxiliaire et le contrôle isolé se construisent avec une preuve Docker reproductible"
status: done
template_version: 1
requirements: []
depends_on: [sty-095]
role: devops
repositories: [agf-studio-back]
---

# sty-097 · L’image auxiliaire et le contrôle isolé se construisent avec une preuve Docker reproductible

## Description

Cette story de livraison fournit les images et la vérification Docker sans lesquelles la première conversation à deux conteneurs ne peut être prouvée.

## Critères d'acceptation

1. **Versions attestées** (`sty-097#c1`)
   **Étant donné** le manifest de méthode et les versions déjà supportées
   **Quand** les images auxiliaire et contrôle sont construites puis démarrées
   **Alors** les outils attestent leurs versions épinglées et refusent une version incompatible

2. **Identités distinctes** (`sty-097#c2`)
   **Étant donné** l'image auxiliaire et son mode de contrôle
   **Quand** leurs configurations sont inspectées et exécutées
   **Alors** le contrôle tourne sous un uid distinct non root, sans réseau, secret, stdin ni socket Docker, avec son seul volume en lecture

3. **Secrets hors image** (`sty-097#c3`)
   **Étant donné** des marqueurs fictifs fournis au lancement
   **Quand** le canal initial stdin est exercé
   **Alors** aucun marqueur n'existe dans image, commande, configuration Docker ou volume, et un second attach n'est pas utilisé

4. **Vérification réelle disponible** (`sty-097#c4`)
   **Étant donné** un moteur Docker de recette et des remotes jetables
   **Quand** l'entrée dédiée de vérification runtime est lancée
   **Alors** elle produit des rapports de tests réels et nettoie seulement ses ressources étiquetées ; Docker absent est indisponibilité, jamais succès ou tests sautés

5. **Ancienne image préservée** (`sty-097#c5`)
   **Étant donné** le harnais CLI livré
   **Quand** la nouvelle image est ajoutée
   **Alors** ses versions et son protocole ne sont pas remplacés par un harnais maison

## À préserver

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — démarrage et validations métier
- adr-020, adr-024, adr-025
- agf-studio-back:container/Dockerfile — harnais CLI existant
- agf-studio-back:ci/unit — les tests Docker exigent une entrée dédiée

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Image/CI constitue un préalable réel au pod ; versions attestées, contrôle non root distinct, stdin unique et Docker indisponible jamais présenté réussi.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-02 · Verdict global : excellent — sty-097 est vérifiée sur agf-studio-back@3a16ad38ffeaf7c33881745c99cd18a06ca63206 après revue indépendante du candidat 69a1b4b et autorisation d’intégration locale par l’orchestrateur. [observé] c1 : manifest et source de méthode épinglés, attestation réelle Git, Python, uv, méthode et Java 21, refus du manifest incompatible. c2 : contrôle réel sous uid/gid 10003 distinct, sans réseau, stdin, secret ni socket, racine et seul volume check en lecture ; accès au Git privé et écriture refusés. c3 : canal stdin initial borné, un attach, marqueurs fictifs absents de la configuration, des logs, de l’image et des volumes ; frames malformées refusées sans écho. c4 : dix tests CI passent sur l’arbre intégré, dont cinq Docker, et six contrôles Docker indépendants passent ; deux arbres de commits distants produisent des findings distincts, les enfants expirés sont arrêtés, les ressources étiquetées sont nettoyées ; Docker absent produit une erreur et aucun succès sauté. c5 : ancienne image Copilot identique, aucun harnais de remplacement ni activation du runtime. [mesure] Rapports /tmp/agf-sty097-integrated et /tmp/agf-sty097-independent ; zéro échec, erreur ou saut dans les runs réussis.
  - Raison : Revue critique, cas limites et lacunes de vérification sans constat bloquant ; preuves exécutées sur Docker réel, état git propre et intégration additive sans conflit. Le mode service reste fermé jusqu’aux handlers de sty-099. La clôture ne change ni les critères ni le template et ne prétend pas à une approbation humaine.
  - Décidé par : reviewer
- **d4** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
