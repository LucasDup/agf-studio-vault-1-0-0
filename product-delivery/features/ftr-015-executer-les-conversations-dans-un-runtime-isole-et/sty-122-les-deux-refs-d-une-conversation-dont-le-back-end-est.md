---
id: sty-122
type: story
title: "Les deux refs d'une conversation dont le back end est mort avant CLOSE sont supprimées par un auxiliaire relancé"
status: draft
template_version: 1
requirements: [req-089]
depends_on: [sty-104]
role: builder
repositories: [agf-studio-back]
---

# sty-122 · Les deux refs d'une conversation dont le back end est mort avant CLOSE sont supprimées par un auxiliaire relancé

## Description

Quand le back end meurt avant d'avoir envoyé CLOSE pour une conversation fusionnée, dont le démarrage a supprimé le pod, les deux refs propres de cette conversation sont supprimées, sans quoi le nettoyage reste inconnu pour toujours.

## Critères d'acceptation

- `req-089#ac2` « Une publication impossible est visible » — le nettoyage incertain d'une conversation close reste visible jusqu'à la preuve, puis s'achève.

1. **Un auxiliaire fermé relancé exécute CLOSE** (`sty-122#c1`)
   **Étant donné** une conversation fusionnée dont le back end est mort avant l'envoi de CLOSE, dont les restes du pod ont été supprimés au démarrage (sty-104#c6) et dont les deux refs propres existent encore
   **Quand** le back end démarre
   **Alors** les deux refs sont supprimées avec les gardes SHA, jamais main, par le mécanisme que sty-122#q1 fixe
   **Et** rien d'autre que ces deux refs n'est supprimé

2. **Une absence prouvée seulement** (`sty-122#c2`)
   **Étant donné** ce CLOSE relancé, dont la réponse est perdue ou dont une ref a été recréée avec un autre SHA
   **Quand** le nettoyage est repris
   **Alors** le nettoyage de la conversation reste unknown tant que l'absence des deux refs n'est pas prouvée, et devient completed seulement après cette preuve
   **Et** une ref recréée est préservée, sans retirer la publication déjà prouvée

3. **Seules les conversations closes** (`sty-122#c3`)
   **Étant donné** une conversation en cours, une conversation abandonnée dont le pod est conservé, une conversation perdue et une conversation dont l'identifiant d'instance, persisté dans le journal ou l'agrégat de la conversation, n'est pas celui de ce back end
   **Quand** le back end démarre
   **Alors** aucune de leurs refs n'est supprimée par ce mécanisme

## À préserver

- Cette story est obligatoire avant la production : sans elle, une conversation close dont le back end est mort avant CLOSE garde ses deux refs et un nettoyage unknown, sans rien qui puisse les supprimer (sty-104, limite acceptée).
- La conversation perdue n'entre pas ici : sa reprise relève de sty-103.
- La conversation abandonnée n'entre pas ici : son pod est conservé et le balayage de reprise du nettoyage rejoue CLOSE (sty-104#d10) ; cette story ne le change pas.
- Le mécanisme (qui tient le jeton d'écriture, quel espace de travail) n'est pas décidé : adr-028 et adr-025 disent que seul le pod tient ce jeton. C'est sty-122#q1, à l'architecte ; la story reste draft tant qu'elle est ouverte.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — close
- interface conversations (`conversations-v2.json`) — fermeture et état du nettoyage
- sty-104#c3, sty-104#c4, sty-104#c6, sty-104#c7
- adr-028, adr-025

## Décisions

- **d1** · 2026-11-03 · [déclaré] sty-122 est la suite du back end de la limite acceptée de sty-104 (sty-104#d12) : relancer un auxiliaire fermé qui exécute CLOSE pour les conversations dont le back end est mort avant l'envoi de CLOSE, afin que les deux refs de ces conversations soient supprimées et que leur nettoyage puisse s'achever. Elle est obligatoire avant la production. Elle reste draft, en attente d'une revue indépendante. [hypothèse] Les trois critères c1 à c3 sont l'inférence de l'exécution : « auxiliaire fermé » est lu comme un auxiliaire qui ne porte que l'ordre CLOSE ; la conversation abandonnée est incluse, puisque c3 de sty-104 supprime ses refs ; la conversation perdue en est exclue, sa reprise étant celle de sty-103.
  - Raison : [déclaré] Instruction de l'orchestrateur, sur la délégation du product owner du 2026-11-03 : créer cette story en brouillon avec la note « requise avant la production » ; décision de l'exécution autonome, aucun humain ni rôle n'y a participé. [document] sty-104 décision sur la limite (f) et sty-104#c6 : le démarrage supprime les restes du pod mais aucune autre pièce ne peut supprimer les refs. Aucune preuve d'implémentation, aucun statut ni verdict.
  - Décidé par : exécution headless
- **d2** · 2026-11-03 · Verdict global : à corriger — revue indépendante, la story reste draft : (1) c1 suppose que sty-104#c6 a supprimé les restes du pod d'une conversation abandonnée, ce que c6 et les Limites de sty-104 excluent ; (2) le mécanisme de relance d'un auxiliaire fermé, sans pod ni jeton d'écriture, n'est ni décidé ni vérifiable ; (3) c3 ne dit pas comment une conversation d'une autre instance se reconnaît.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless ; je n'ai pas écrit cette story. Relu : sty-122 en entier, d1, sty-104 (c6, c7, Limites, d10 à d12), architecture#d102, adr-024 et agf-studio-back sur la branche sty-104-back (RuntimeClosure.close, RuntimeConversations.resumeCleanups et le nettoyage du démarrage). Ce qui tient : la story est bornée (trois critères, un seul repository), c2 reprend la preuve d'absence de sty-104#c4, et la limite à lever est réelle : resumeCleanups ignore une conversation dont le pod n'existe plus (« Without a pod nothing can be asked »). Constats. (1) élevée : c1 vise une conversation fusionnée ou abandonnée « dont les restes du pod ont été supprimés au démarrage (sty-104#c6) ». c6 ne cible que les conversations fusionnées, les Limites de sty-104 disent que le pod d'une conversation abandonnée n'est pas détruit, et le code le confirme (RuntimeClosure.close : pour un abandon, stopWriters puis nettoyage completed, pod conservé). Pour une conversation abandonnée le pod existe encore et le balayage actuel reprend déjà CLOSE : la prémisse de c1 n'arrive pas, et la ligne Limites de sty-122 la contredit. Restreindre c1 à la conversation fusionnée ou écrire la prémisse exacte. (2) élevée : un auxiliaire fermé relancé après la suppression du pod doit tenir un jeton d'écriture et une copie de travail ; adr-024, adr-025 et architecture#d102 disent que le pod de session tient seul le jeton d'écriture et exécute les opérations de l'auxiliaire. La story ne dit ni où l'auxiliaire tourne, ni d'où vient son jeton, ni quelle image il utilise : c'est une décision d'architecture écrite en [hypothèse] dans d1 (« auxiliaire fermé » lu comme un auxiliaire qui ne porte que CLOSE). Sans elle, « ne détient aucun autre ordre que CLOSE » ne se vérifie pas par un autre que le constructeur. Poser la question à l'architecte ou décider le mécanisme avant ready. (3) moyenne : c3 « conversation d'une autre instance » : une fois le pod supprimé, les labels de c6 n'existent plus ; la story ne dit pas ce qui désigne l'instance propriétaire. (4) faible : elle ne dit pas combien de fois ni à quel rythme le balayage relance l'auxiliaire. Statut non changé : transition set sty-122 ready n'a pas été exécuté.
  - Décidé par : reviewer
- **d3** · 2026-11-03 · [déclaré] Corrections de sty-122 après la revue sty-122#d2 : la story est limitée aux conversations fusionnées (le pod d'une conversation abandonnée est conservé et le balayage de reprise du nettoyage rejoue CLOSE) ; le mécanisme de relance n'est pas décidé et devient la question non bloquante sty-122#q1 à l'architecte, avec les options (a) auxiliaire fermé relancé sous fence avec les jetons stockés et un espace bare vide, (b) suppression des branches par l'API GitLab avec contrôle du SHA, (c) limite acceptée ; c1 ne nomme plus d'auxiliaire ; c3 reconnaît une autre instance par l'identifiant d'instance persisté dans le journal ou l'agrégat. La story reste draft. Le rythme de relance du balayage reste à fixer par la réponse à q1 [hypothèse].
  - Raison : [déclaré] Instruction de l'orchestrateur, sur la délégation du product owner du 2026-11-03, après sty-122#d2 (constats 1 à 4) ; aucun rôle n'a participé. [document] sty-122#d2 ; sty-104#d10 (b), c6 et Limites ; adr-024 et adr-025 (seul le pod tient le jeton d'écriture). Les options viennent de l'orchestrateur et n'ont pas été relues dans agf-studio-back.
  - Décidé par : exécution headless
- **d4** · 2026-11-03 · Verdict global : passable — revue indépendante des corrections : la story est limitée aux conversations fusionnées, c3 a un identifiant d'instance persisté, mais elle reste draft tant que sty-122#q1 (mécanisme, à l'architecte) est ouverte.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless ; je n'ai pas écrit cette story. Relu : sty-122 (c1 à c3, Limites, d3, q1), sty-104 (c6, Limites, d10) et RuntimeClosure.close (un abandon laisse le pod, le balayage rejoue CLOSE). Constats 1 (abandon) et 3 (instance) levés. Constat 2 (mécanisme) : q1 expose bien les trois options et leur coût, mais tant qu'elle est ouverte, c1 (« par le mécanisme que sty-122#q1 fixe ») ne se vérifie pas sans le constructeur et la porte ready échoue par script (question ouverte). Rien à confirmer ligne par ligne avant la réponse. À la réponse, relire c1 et ajouter le critère propre à l'option (a) : seul CLOSE admis. Le critère c3 dépend d'un identifiant d'instance qui doit exister dans le journal ou l'agrégat ; le constructeur le vérifiera. Faible : l'adr-028 accepté fait de cette story le lieu du trou restant, ce que ses Limites devraient citer.
  - Décidé par : reviewer
- **d5** · 2026-11-05 · adr-028 remplace adr-024 (acceptée le 2026-11-05) ; les règles citées sont inchangées, seul l'ordre de la clôture change. Décidé par : Analyst.
  - Raison : adr-024 est devenu superseded à l'acceptation d'adr-028 (VLT-07) ; la citation du ticket suit l'ADR en vigueur.
  - Décidé par : analyst

## Questions ouvertes

- **q1** · 2026-11-03 · open · Qui tient le jeton d'écriture et quel espace de travail utilise la suppression des deux refs d'une conversation fusionnée dont le back end est mort avant CLOSE et dont le pod a été supprimé au démarrage (sty-104#c6) ? adr-024 et adr-025 disent que seul le pod tient le jeton d'écriture et exécute les ordres de l'auxiliaire ; il n'y a plus de pod. Options : (a) le back end relance un auxiliaire fermé, sous fence, sur une génération neuve, avec les jetons GitLab stockés de la conversation, un espace de travail bare vide et seul CLOSE admis ; (b) le back end supprime les branches par l'API GitLab, avec un contrôle du SHA ; (c) la limite est acceptée (nettoyage unknown, refs conservées). Chaque option change ou contourne une règle d'adr-024 ; le critère c1 attend la réponse.
  - Posée par : exécution headless
  - Responsable : architect
  - Bloquante : non
