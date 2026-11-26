---
id: sty-089
type: story
title: Le profil complet conserve les espaces dans MongoDB par un écrivain unique
status: done
template_version: 1
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-089 · Le profil complet conserve les espaces dans MongoDB par un écrivain unique

## Description

Story de livraison partagée par ftr-007 et ftr-015 : le back end dispose de la connexion MongoDB et d'un service unique de persistance des espaces, indispensables au stockage des credentials et aux espaces du runtime complet, sans activer ce profil ni modifier la phase locale en mémoire.

## Critères d'acceptation

1. **L'espace survit au redémarrage** (`sty-089#c1`)
   **Étant donné** une MongoDB de test et un espace créé par le service des espaces
   **Quand** une nouvelle instance du service relit cet espace
   **Alors** elle retrouve son trigramme, son vault et les repositories liés sans copier les artefacts du vault en base

2. **La création répétée garde un seul espace** (`sty-089#c2`)
   **Étant donné** deux créations concurrentes du même trigramme
   **Quand** elles aboutissent
   **Alors** un seul document espace existe et aucun état existant n'est effacé

3. **Une version périmée ne remplace pas l'état courant** (`sty-089#c3`)
   **Étant donné** deux écritures calculées à partir de la même version d'un espace
   **Quand** la première réussit puis la seconde tente de s'enregistrer
   **Alors** la seconde est refusée sans écraser le résultat de la première

4. **La phase locale actuelle ne requiert pas MongoDB** (`sty-089#c4`)
   **Étant donné** la configuration locale en mémoire existante
   **Quand** l'application démarre sans MongoDB
   **Alors** les lectures et conversations locales gardent leur comportement actuel

5. **Une base indisponible ne produit pas de réussite fictive** (`sty-089#c5`)
   **Étant donné** le service persistant activé et sa base indisponible
   **Quand** une lecture ou une écriture est demandée
   **Alors** elle termine en échec explicite dans son délai configuré
   **Et** aucune valeur de connexion sensible n'est journalisée

6. **La mutation reste dans son espace** (`sty-089#c6`)
   **Étant donné** deux espaces persistés et la version courante de chacun
   **Quand** les repositories liés du premier sont remplacés
   **Alors** le second espace reste inchangé
   **Et** les autres champs du premier espace sont conservés

## À préserver

- Aucun endpoint de credentials ni valeur de token n'est ajouté par cette story ; leur chiffrement appartient à sty-055.
- L'activation du runtime complet dépend de ftr-015 ; cette fondation ne doit pas remplacer le profil local par une variante partiellement persistante.
- Les tests de persistance utilisent une vraie MongoDB isolée, avec recréation du service, et non seulement un double en mémoire.
- La création répétée ne réinitialise pas un espace existant ; une association du même trigramme à un autre vault est refusée.
- Le service des espaces ne possède ni les conversations ni leurs verrous d'espace ; il expose des opérations ciblées, pas un remplacement arbitraire de document.
- L'accord d'hébergement partagé d'architecture#q29 ne bloque pas cette vérification locale.

## Références

- adr-018 — agrégat espace et service unique d'écriture
- architecture — contrat interne « Persistance des espaces et chiffrement partagé », formes et erreurs de la fondation
- adr-025 — entrée en vigueur du profil local complet
- sty-055 — consommateur de cette fondation
- `agf-studio-back:pom.xml` — Spring Boot existant sans connectivité MongoDB
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/local/LocalChat.java` — profil local en mémoire à préserver

## Décisions

- **d1** · 2026-11-01 · [déclaré] Cette story de livraison sans requirement propre appartient au backlog partagé de ftr-007 et ftr-015 ; son déplacement conserve son ID, ses six critères et la dépendance de sty-055.
  - Raison : L'orchestrateur autorise la préparation indépendante de la fondation MongoDB commune ; la frontière de persistance est documentée dans l'architecture et l'activation du runtime reste hors de cette story.
  - Décidé par : architect
- **d2** · 2026-11-01 · Verdict global : excellent — les six critères et le contrat des espaces sont cohérents avec adr-018 et adr-025 ; tranche de fondation indépendante, unicité et comparaison de révision atomiques, panne distincte d'une absence, absence de client MongoDB dans le profil actuel, préservation des champs non possédés et vérification par MongoDB réelle. Aucun constat bloquant ; le contrat de chiffrement est exclu de cette revue.
  - Raison : Revue indépendante de la préparation, du code existant et des six gates de readiness ; décision de construction confirmée par l'orchestrateur après cette revue. Aucune revue du futur code n'est revendiquée.
  - Décidé par : reviewer
- **d3** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d4** · 2026-11-01 · Verdict global : excellent — revue de code indépendante par le run next_wave_review, sans constat bloquant, et acceptation de l'orchestrateur après réussite terminale des vérifications sur agf-studio-back@d7fa51e3894c06895283e29ec0ef6d1bc6b543ce. sty-089#c1 : nouvelle instance et nouveau client relisent la MongoDB réelle ; c2 : douze créations concurrentes et création répétée conservent le gagnant ; c3 : deux écritures CAS produisent un seul gagnant et refusent la version périmée ; c4 : démarrage applicatif réel sans client MongoDB par défaut, configuration locale inchangée et suite locale existante ; c5 : les trois opérations en panne terminent dans leur budget avec codes fixes, sans cause brute ni canary de credential dans les logs ; c6 : mutation ciblée, autre espace et champs futurs conservés. ci/unit : 793 tests dans 82 classes, zéro échec/erreur et trois skips préexistants dépendant de l'environnement ; ci/mongo : 8 tests réels, zéro échec/erreur/skip ; ci/build et git diff --check réussis. MongoDB 8.0.12 épinglée par digest, driver 5.5.1. Main intégré localement par fast-forward, sans push.
  - Raison : Preuves : /tmp/agf-sty089-unit.log et /tmp/agf-sty089-unit/junit ; /tmp/agf-sty089-mongo-final.log et /tmp/agf-sty089-mongo-final/junit ; /tmp/agf-sty089-build.log. La revue du code est celle du run indépendant, pas une auto-approbation du builder. Tous les critères sont vérifiés ; la story conserve désormais sa forme de livraison.
  - Décidé par : reviewer
- **d5** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
