---
id: sty-094
type: story
title: "Le clone de lecture avance depuis le remote sous son verrou propre"
status: done
template_version: 1
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-094 · Le clone de lecture avance depuis le remote sous son verrou propre

## Description

Cet enabler partagé de livraison donne au runtime et à la progression un clone de lecture distant isolé et relu sous verrou, sans activer les conversations persistantes ni remplacer la preuve produit de fraîcheur.

## Critères d'acceptation

1. **Un clone géré appartient à un seul espace** (`sty-094#c1`)
   **Étant donné** deux espaces configurés avec leurs remotes et un dossier de données réservé au backend
   **Quand** leur gestion distante est explicitement activée
   **Alors** chacun dispose d'un clone de lecture complet dans son propre dossier, exposé par son seul nom de catalogue
   **Et** un clone incomplet, un remote différent ou un chemin sortant du dossier autorisé n'est jamais servi, sans toucher à la copie de travail de l'utilisateur.
2. **La relecture avance ensemble la branche et les fichiers** (`sty-094#c2`)
   **Étant donné** un clone propre et un second clone qui pousse un commit sur le vrai remote de test
   **Quand** le backend démarre, reçoit une demande explicite d'actualisation ou atteint l'échéance périodique
   **Alors** il fait fetch puis une avance rapide seule de la branche et de sa copie de travail par le port git prévu
   **Et** l'intervalle configuré est strictement positif et au plus 30 secondes ; une configuration hors borne est refusée.
3. **Aucune lecture ne voit un arbre intermédiaire** (`sty-094#c3`)
   **Étant donné** des lectures simultanées des scripts de la méthode et une avance retenue par une barrière de test
   **Quand** le clone change de HEAD
   **Alors** chaque lecture complète observe un seul arbre, avant ou après l'avance, sous le même verrou partagé/exclusif propre à ce clone
   **Et** les caches de progression et de guide liés à l'ancien HEAD sont invalidés sans bloquer les lectures d'un autre espace.
4. **Un clone modifié ou divergent n'est pas écrasé** (`sty-094#c4`)
   **Étant donné** un changement local non committé, un commit local absent du remote, un remote réécrit ou une branche distante supprimée
   **Quand** une relecture est demandée
   **Alors** le backend refuse toute avance destructive, laisse les fichiers et le HEAD local intacts et expose une cause typée
   **Et** il ne fait ni reset forcé, rebase, commit ni push pour réparer ce clone.
5. **Seul le token dédié autorise un appel distant** (`sty-094#c5`)
   **Étant donné** un token du vault fourni par le port de credentials et des credentials git du poste présents
   **Quand** le backend contacte le remote
   **Alors** seul le token dédié est utilisé en mémoire et aucun token ne subsiste dans une URL, la configuration git, les logs ou les erreurs
   **Et** l'absence ou le refus du token ne déclenche aucun repli vers les credentials du poste ni accès distant non autorisé.
6. **Une panne est bornée et ne prouve pas la fraîcheur** (`sty-094#c6`)
   **Étant donné** un remote muet ou un token refusé après une relecture réussie
   **Quand** la relecture suivante échoue
   **Alors** elle termine dans son budget configuré, conserve le dernier clone complet et son dernier instant de réussite sans annoncer une nouvelle synchronisation
   **Et** le backend reste disponible et réessaie à l'échéance suivante ; le résultat distingue absence de clone, refus, divergence et indisponibilité.
7. **La marche locale actuelle reste indépendante** (`sty-094#c7`)
   **Étant donné** une application dans son profil de lecture ou son runtime local éphémère actuel sans activation des clones gérés
   **Quand** elle démarre et consulte son catalogue
   **Alors** aucun clone ni fetch distant n'est lancé, aucun MongoDB ou pod n'est activé et ses routes existantes restent utilisables.
8. **L'avance après publication utilise le même mécanisme** (`sty-094#c8`)
   **Étant donné** une tête publiée et une relecture périodique concurrente
   **Quand** le service de conversation demande que le clone de lecture atteigne cette tête prouvée
   **Alors** il obtient une preuve du HEAD servi sous le même verrou, ou un échec explicite, sans opération git concurrente sur ce clone
   **Et** une tête déjà atteinte réussit sans mutation supplémentaire ; aucune annonce de fusion n'est produite par cet enabler.

## À préserver

- Cette tranche réalise l'adapter de lecture et ses consommateurs ; la mesure navigateur de 60 secondes reste sty-093.
- Les clones de code liés, les pods de session et les tokens persistants de la connexion ne sont pas ajoutés ; leur périmètre reste ftr-004, ftr-007 et ftr-015.
- Les remotes réels jetables, les lectures concurrentes et les recherches de marqueurs de secrets font partie des preuves ; un faux port seul ne suffit pas.

## Références

- adr-023 — relecture périodique, avance rapide et verrou propre au clone.
- adr-025 — données locales séparées, tokens dédiés et activation du runtime.
- ftr-015 — consommateur runtime de l'avance après publication.
- ftr-027 — consommateur progression ; sty-093 apporte la mesure distante complète.
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/port/outbound/VaultCatalogPort.java` — catalogue de lecture actuel à préserver.
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/ConfiguredVaultCatalogAdapter.java` — adaptation actuelle des chemins déclarés.

## Décisions

- **d1** · 2026-11-01 · Verdict global : excellent — les huit critères sont cohérents avec adr-023/025, vérifiables et couvrent les erreurs ; les six gates ready sont validées. Le bail partagé couvre toute lecture agrégée, le remote et la branche sont fixés par configuration et le token vient du seul port explicitement configuré par espace.
  - Raison : Revue indépendante des artefacts et du code existant ; aucune erreur mécanique ni question ouverte. L'orchestrateur accepte les précisions avant construction ; aucun credential implicite ni activation du runtime complet.
  - Décidé par : reviewer
- **d2** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-02 · Verdict global : excellent — les huit critères sont vérifiés. c1 : clones isolés, identité et chemins contrôlés ; c2 : vrais remotes et avance rapide périodique ; c3 : bail couvrant les trois lectures, invalidation par HEAD et indépendance des espaces ; c4 : arbres modifiés, divergents ou remotes réécrits conservés ; c5 : seul credential dédié, absence sans repli et erreurs nettoyées ; c6 : panne bornée conservant le dernier arbre complet ; c7 : profil historique inchangé sans activation ; c8 : preuve de tête par le même verrou après publication. Les trois blocages de revue sont corrigés et la correction de démarrage a une nouvelle revue indépendante. [mesure] Révision intégrée agf-studio-back@859eec2 et agf-studio-front@fdbc8fd : 378 tests backend et 532 tests front combinés, builds réussis ; revue finale indépendante de 31 tests, sans échec ni skip. Preuves : /tmp/agf-refresh-login-review-handoff.json et /tmp/agf-login-refresh-release-verification/summary.json.
  - Raison : [observé] Revue indépendante, preuves relues et contrôles propres exécutés ; intégration locale acceptée par le coordinateur, sans push ni approbation humaine inventée.
  - Décidé par : reviewer
- **d4** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
