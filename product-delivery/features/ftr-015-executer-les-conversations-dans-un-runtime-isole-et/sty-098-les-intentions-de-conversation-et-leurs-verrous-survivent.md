---
id: sty-098
type: story
title: "Les intentions de conversation et leurs verrous survivent à la recréation du service"
status: done
template_version: 1
requirements: []
depends_on: [sty-089, sty-091]
role: builder
repositories: [agf-studio-back]
---

# sty-098 · Les intentions de conversation et leurs verrous survivent à la recréation du service

## Description

Cet enabler de livraison rend l'agrégat conversation et ses verrous durables avant le premier pod, sans activer un profil ni recopier un artefact.

## Critères d'acceptation

1. **État et écrivain uniques** (`sty-098#c1`)
   **Étant donné** une vraie base MongoDB isolée contenant conversations et space-locks
   **Quand** le service est recréé après écritures
   **Alors** état, messages chiffrés et intentions sont retrouvés par leur unique service écrivain, sans copie des artefacts

2. **Réservation avant émission** (`sty-098#c2`)
   **Étant donné** deux demandeurs concurrents d'une génération, séquence ou requestId
   **Quand** ils réservent leur intention
   **Alors** un seul CAS gagne ; même contenu retrouve l'intention et autre contenu est refusé, avant tout ordre de pod

3. **Réponse de stockage incertaine** (`sty-098#c3`)
   **Étant donné** une écriture dont la réponse est perdue
   **Quand** le service prépare un envoi
   **Alors** il relit l'intention prouvée ou reste indisponible, sans émettre deux fois ni se replier en mémoire

4. **Secrets et événements** (`sty-098#c4`)
   **Étant donné** des messages marqueurs et un secret de pod
   **Quand** ils sont masqués puis persistés avec événements et résultat terminal
   **Alors** les données concernées sont chiffrées via le port commun et le terminal est durable avant libération du verrou

5. **Reprise du verrou** (`sty-098#c5`)
   **Étant donné** un bail expiré et un ancien propriétaire encore actif
   **Quand** un nouveau propriétaire veut le reprendre
   **Alors** l'expiration seule n'autorise aucun effet ; le jeton de clôture durable exige une preuve de fence avant reprise

## À préserver

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- adr-018, adr-019, adr-021, adr-024
- sty-089, sty-091

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Un seul écrivain, CAS durable et réservations avant émission, écritures incertaines relues, chiffrement et fence requis ; fondations sty-089/091 livrées.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-02 · [déclaré] Une phase terminée ne suffit pas à libérer un verrou : le résultat durable classe aussi la mutation de l’intention originale et conserve unknown jusqu’à preuve.
  - Raison : Correction demandée par l’orchestrateur après la reproduction indépendante de COMPLETED avec STATE_UNPROVEN. Les refus prouvés sans mutation distante incertaine restent libérables ; PUSHED et le dernier push prouvé exigent APPLIED sur le PUSH, le requestId public et le HEAD correspondants. Le message terminal est persisté sans lever l’exclusion d’un effet non prouvé. Cette correction applique adr-024 et ne vaut ni revue du code corrigé ni clôture de sty-098.
  - Décidé par : exécution headless
- **d4** · 2026-11-02 · [déclaré] Une preuve qui résout les effets inconnus permet une reprise explicite de la même génération, sous révision, propriétaire, clôture et bail actif courants, sans réallocation forcée.
  - Raison : Correction demandée par l’orchestrateur après la reproduction indépendante de UNKNOWN conservé malgré un résultat prouvé et un bail libéré. La transition refuse tout effet émis non prouvé, conserve messages, approbations, fusion et verrous, puis laisse le demandeur libérer les verrous admissibles et ouvrir un nouveau tour. Elle ne vaut ni publication, ni fusion, ni clôture de sty-098 ; une nouvelle revue indépendante reste nécessaire.
  - Décidé par : exécution headless
- **d5** · 2026-11-02 · Verdict global : excellent — Les cinq vérifications de sty-098 sont prouvées après revue indépendante, correction des résultats inconnus et reprise explicite de la même génération ; intégration locale acceptée par l’orchestrateur.
  - Raison : [observé] Code intégré dans agf-studio-back@944df792de74991167d82c75c42b2b2f6dfe86cc après le protocole 39643dc, sans conflit ni activation. [mesure] c1 : stockage réel MongoDB, recréation du client/service et redémarrage du conteneur conservent état, messages chiffrés et verrous. c2 : CAS concurrents, réservations de génération et séquence, contenu immuable et permis uniques d’allocation/émission. c3 : réponse d’écriture perdue puis relecture exacte, absence de permis en cas d’incertitude, aucune réémission ni repli mémoire. c4 : masquage puis chiffrement contextualisé, événements et terminal atomiques ; un effet inconnu garde l’exclusion, sa preuve autorise reprise puis nouveau tour sans perdre le terminal. c5 : expiration seule refusée, preuve de fence liée au propriétaire et au défi, anciens propriétaires refusés. La revue finale ajoute cinq sondes MongoDB indépendantes, dont reprise après redémarrage, second effet non résolu, propriétaires/révisions/générations périmés et un unique gagnant CAS. Sur l’arbre intégré : 36 tests MongoDB réels et 406 tests ciblés sur 20 classes, zéro échec/erreur/skip, package réussi. Preuves : /tmp/agf-journal-integrated-summary.json et /private/tmp/agf-journal-release-review/results.txt. Les obligations explicites du consommateur de flux et du fournisseur authentifié de fence restent leurs contrats ; aucune preuve Docker/Git/API du runtime complet n’est revendiquée. Le ticket conserve son template une fois done.
  - Décidé par : reviewer
- **d6** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
