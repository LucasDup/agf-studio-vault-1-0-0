---
id: sty-099
type: story
title: "Une conversation ouverte dans le navigateur travaille dans deux conteneurs réellement isolés"
status: done
template_version: 1
requirements: [req-031, req-032, req-033]
depends_on: [sty-095, sty-096, sty-097, sty-098]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-099 · Une conversation ouverte dans le navigateur travaille dans deux conteneurs réellement isolés

## Description

L'utilisateur ouvre une conversation durable depuis le navigateur et voit un premier tour du harnais dans un vrai pod Docker à deux conteneurs.

## Critères d'acceptation

- `req-031` — preuve initiale des frontières de la tranche traversante ; la matrice complète reste à l'activation.
- `req-032`, `req-033` — messages et secrets de ce premier parcours.

1. **Parcours traversant réel** (`sty-099#c1`)
   **Étant donné** deux espaces configurés et une identité de recette injectée par les ports acceptés
   **Quand** le navigateur ouvre une conversation v2 dans le second espace et demande un tour contrôlé au harnais existant
   **Alors** l'auxiliaire clone le bon remote, le CLI travaille dans le volume autorisé et le terminal durable apparaît via les vrais événements

2. **Montages et réseau** (`sty-099#c2`)
   **Étant donné** le pod créé
   **Quand** les processus et configurations réels sont inspectés
   **Alors** CLI et auxiliaire partagent seulement leur réseau de conversation ; CLI ne voit ni git privé, code modifiable, token GitLab, clé backend ni socket ; backend ne monte aucun volume de session

3. **Identité persistée** (`sty-099#c3`)
   **Étant donné** une création répétée avec le même requestId
   **Quand** le navigateur relit l'opération puis la conversation
   **Alors** un seul pod vivant et une branche calculée une seule fois existent, sans branche ou chemin choisi par le navigateur

4. **Échec partiel** (`sty-099#c4`)
   **Étant donné** un échec entre réseau, volumes et lancement d'un conteneur
   **Quand** l'ouverture échoue
   **Alors** aucune conversation prête n'est annoncée et seules les ressources possédées sont nettoyées avec état durable explicite

5. **Lecture signée** (`sty-099#c5`)
   **Étant donné** un artefact du HEAD de conversation
   **Quand** le navigateur le lit
   **Alors** le backend obtient l'objet via la réponse signée de l'auxiliaire et refuse chemin interdit, mauvais HEAD ou signature invalide

## À préserver

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — open, read, status et fence
- interface conversations (`conversations-v2.json`) — création, détail, messages et événements
- adr-024, adr-025
- sc-010, sc-016
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/DockerContainerEngine.java — moteur à adapter sans montage backend

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Première tranche réellement traversante navigateur/deux conteneurs/SSE ; second espace, montages/réseau, création idempotente, échec partiel et lecture signée couverts.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-02 · [déclaré] Le navigateur demande Prefer: return=representation lors du suivi des opérations ; le serveur renvoie alors la représentation Operation existante avec HTTP 200, Preference-Applied et Cache-Control: no-store. Sans cette préférence, la redirection 303 reste inchangée.
  - Raison : Une réponse 303 manuelle devient opaque dans Fetch et son corps ne peut pas être lu par le traceur de bureau ; clarification bornée approuvée par le superviseur.
  - Décidé par : superviseur AGF
- **d4** · 2026-11-02 · [observé] La recette de sty-099 utilise une identité injectée de test ; le cookie de session livré reste limité à /api/v1 et le profil complet de production demeure indisponible. La migration sûre du cookie et des parcours vers v2 est obligatoire dans sty-105#c1, puis vérifiée avant activation par sty-106#c1 et sty-106#c2. La fermeture des consommateurs de secrets à la déconnexion, à expiration et à révocation reste à prouver dans sty-053, au titre de req-058#ac5, req-058#ac7 et req-058#ac8 ; cette story reste in-progress. Le nettoyage de démarrage borne sty-099 sans prétendre livrer la restauration de sty-103. Toute recette de cette tranche reste sur bureau, selon prd#d52.
  - Raison : L’orchestrateur exige ces suites explicites avant toute activation ; le premier parcours injecté ne prouve ni la migration des cookies ni tout le cycle de vie de la session.
  - Décidé par : superviseur AGF
- **d5** · 2026-11-02 · [mesure] La recette finale sur bureau a été exécutée sur agf-studio-back 81b3587 et agf-studio-front 86cb96a, après intégration isolée des changements GitLab livrés. Un opérateur indépendant a ouvert le second espace, provoqué la perte du corps de la première réponse réelle puis réessayé avec le même requestId, soumis un seul tour Copilot réel en lecture seule, observé les événements durables, lu l’artefact au HEAD exact et rechargé le résultat à 1280 et 1400 pixels. Le compagnon a vérifié deux conteneurs, le partage du namespace réseau CLI/auxiliaire, le backend comme seul autre membre du réseau et une seule branche privée. L’échec partiel réel nettoie les seules ressources possédées et conserve un volume témoin ; les signatures de réponse manquantes ou altérées provoquent un refus public 503 et un état durable UNKNOWN. Les preuves expurgées et leur correspondance c1–c5 sont conservées dans agf-studio-back 1d8c5ed, README et container/runtime-acceptance/evidence/2026-11-02. Tous les processus et ressources de recette possédés ont été nettoyés.
  - Raison : La recette indépendante complète la première preuve API sans réduire les critères. Les tests restent attribués à leurs exécutions : 1366 tests backend hors Docker, dont 3 ignorés, puis 42 tests Mongo ; 132 tests bureau et 8 scénarios navigateur synthétiques, sans échec final. L’identité reste injectée, le profil de production indisponible, les suites d4 inchangées et le statut in-progress en attente de la revue finale et de l’intégration autorisée.
  - Décidé par : exécution headless
- **d6** · 2026-11-02 · Verdict global : bon — [document] La revue finale indépendante runtime_final_review accepte sty-099 pour sa tranche bureau bornée ; aucun blocage concret trouvé. Les cinq vérifications sty-099#c1 à sty-099#c5 sont satisfaites avec leur provenance conservée. Chaque critère cité et chaque vérification propre à la story a été vérifié dans cette portée initiale ; la story ne sera jamais remise au goût d’un template plus récent une fois done.
  - Raison : La revue était en lecture seule, sans nouveau tour fournisseur, intégration ni changement de statut par reviewer. c1 : second espace, un tour Copilot réel en lecture seule, flux et rechargement ; c2 : deux conteneurs et namespace réseau partagé contrôlés par le compagnon ; c3 : réponse perdue puis même requestId, un pod et une branch ; c4 : échec partiel Docker réel, nettoyage possédé et aucune réallocation ; c5 : HEAD exact, refus mauvais HEAD et clé inconnue, HTTP signé réel avec Mongo et réponse publique MockMvc 503/état UNKNOWN, plus tests unitaires des chemins interdits. Les erreurs SSE au repos du navigateur ne prouvent pas le rejeu ; celui-ci est prouvé par le compagnon depuis le curseur zéro. Les preuves et les comptes de tests de d5 restent attribués à leurs exécutions. L’identité injectée ne prouve pas l’activation de production, le cycle de session ni la reprise complète : sty-105, sty-106, sty-053 et sty-103 restent à livrer, sans recette mobile ni écriture distante.
  - Décidé par : reviewer
- **d7** · 2026-11-02 · [déclaré] L’orchestrateur accepte la clôture de la seule tranche bureau de sty-099 après le verdict final indépendant et l’intégration locale des heads figés agf-studio-back 65850480dd7f4b01e4fef0baf166da8165e61af0 et agf-studio-front 86cb96afcdd2392d04789ef77af57bd7c8baa99f. ftr-015 reste ready ; sty-053 et sty-041 gardent leur statut. Aucun push ni déploiement n’est autorisé par cette clôture.
  - Raison : [observé] Les mains initiales a56d8286c105dbfbdbbdbd1b4c2c701697a1b368 et cb1f4f417605e0f6aa639e26f0fc7d2eec1896c2 étaient inchangées et ancêtres des candidats propres ; les deux intégrations sont des avances rapides. Depuis la recette backend 81b3587, le delta final ne concerne que documentation et preuves. Le checkout frontend canonique df264db et le travail concurrent du vault sont préservés. Les limites et suites de d4 et d6 restent en vigueur.
  - Décidé par : exécution headless
- **d8** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
