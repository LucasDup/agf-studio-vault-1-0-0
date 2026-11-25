---
id: adr-042
type: adr
title: "La rétention d'un pod de session reste inférieure d'un jour à la durée de l'autorité de son conteneur de sortie, d'une seule source"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-25
decided_by: Product owner d'agf-studio
---

# adr-042 · La rétention d'un pod de session reste inférieure d'un jour à la durée de l'autorité de son conteneur de sortie, d'une seule source

## Porte sur

agf-studio-back (point d'entrée `egress`, gabarit du Job de session, service de conversation et sa rétention du pod, banc d'adr-030) ; profil partagé sur EKS et profil local sur kind (adr-036) ; cap-super-agent ; adr-028, adr-030, adr-032, adr-033, adr-034, adr-037

## Empêche

Un pod de session qui vit plus longtemps que l'autorité de son conteneur de sortie : son CLI, relancé dans le même pod après une sortie à l'inactivité (adr-028), refuse alors de démarrer faute de joindre `api.github.com`. Deux builders qui fixent chacun l'une des deux durées, l'un dans le proxy, l'autre dans le back end, ou un back end qui borne ses pods sur une valeur que l'image lancée n'a pas. Une rétention qui, à l'échéance, supprime un pod au milieu d'un rebase, ou qui attend sans fin une fusion restée en suspens.

## Règle

**Les deux durées, d'une source.** Le back end fixe la durée de l'autorité, 7 jours, dans sa configuration, et la passe au conteneur de sortie par une variable de la liste fixe du gabarit du Job de session ; le conteneur de sortie crée son autorité et sa feuille pour cette durée et refuse de démarrer sans elle. La rétention du pod d'adr-028 vaut au plus cette durée moins un jour, comptée depuis la création du Job (`creationTimestamp` lu par l'adaptateur, adr-037), non depuis une horloge du back end ; le back end refuse de démarrer si la rétention réglée dépasse cette borne, et un test le vérifie.

**L'échéance.** À l'échéance de la rétention, un tour ou une étape machine en cours se termine d'abord, dans le jour de marge. Une fusion en attente de l'utilisateur ou en conflit est abandonnée : l'auxiliaire pousse d'abord la tête du rebase en cours, résolutions approuvées comprises, sur la ref `agf-studio/wip/conv-{id}` comme le commit de travail, puis lance `rebase --abort` ; l'opération passe `bloquee` en le disant à l'utilisateur, qui la relance par un nouveau « OK » sur la génération suivante, où le super agent reprend les résolutions de cette ref. Aucun commit ni aucune résolution approuvés ne sont perdus. Puis le pod est supprimé après le commit de travail, comme adr-028 le dit, et la conversation reprend à la prochaine ouverture par la reprise d'adr-030, avec une session de l'utilisateur, à la génération suivante (adr-037). Le banc d'adr-030 éprouve une échéance pendant un tour et pendant une fusion en conflit.

### Ce que cet adr change dans `adr-034`, `adr-028`, `adr-033` et `adr-030`, qui restent `accepted` pour le reste

Selon architecture#d122 :

- `adr-034`, « Déchiffrement, pour ce seul nom » : « une durée courte » vaut 7 jours, avec la règle « Les deux durées, d'une source ».
- `adr-028`, « Le pod de session » : « à l'expiration de la rétention du pod, sans condition » se lit avec la règle « L'échéance » : sans autre condition que la fin, dans le jour de marge, du tour ou de l'étape en cours.
- `adr-033`, « La garde des Jobs est dans le code du back end », puce « Ce que les gabarits fixent » : « des variables d'environnement d'une liste fixe » compte aussi la durée de l'autorité du conteneur de sortie.
- `adr-028`, « Conflit ou erreur du contrôle » : « l'étape 1 se poursuit, arrêt après arrêt, jusqu'au push de la tête rebasée » vaut aussi à l'échéance de la rétention, où la tête du rebase en cours est poussée sur la ref de travail avant l'abandon.
- `adr-030`, « Le banc de panne » : « Un test d'injection tue le pod pendant un tour, pendant `pending-push`, à chaque étape machine de « OK » » éprouve aussi l'échéance de la rétention pendant un tour et pendant une fusion en conflit.

## Pourquoi

Le Job de session n'a pas d'`activeDeadlineSeconds` (adr-032) ; à l'inactivité, le back end peut faire sortir le CLI et le laisser relancer dans le même pod (adr-028) ; le CLI valide son jeton par `api.github.com` avant tout tour [document] (sonde locale SP-1 du 2026-11-25, constat S1, sur laquelle repose adr-034). L'autorité vaut 7 jours en constante du conteneur de sortie construit au jalon 3 [observé] (`agf-studio-back:container/auxiliary/egress.py`, branche `build/kind-m3-egress`, commit `395eda6`) ; or le back end prend cette image par digest (adr-033), d'un commit qui peut différer du sien : seule une valeur passée par le back end tient à l'exécution. La rétention du code passe son tour tant qu'un tour tourne ou qu'une opération est en cours [observé] (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeConversations.java`, `main`), ce qui laisserait une fusion en attente garder le pod au-delà de l'autorité ; un rebase en conflit n'existe que dans le pod, d'où l'abandon propre plutôt qu'une suppression à l'aveugle. La rétention d'adr-028 borne déjà la vie du pod et préserve le travail (commit de travail, refs `draft` et `approved`) : la caler sous l'autorité ne demande aucun mécanisme nouveau. Conséquence : au plus tous les 6 jours, l'agent repart d'un extrait de l'historique, non de sa session native (adr-030, « La reprise du contexte »), et l'utilisateur en est prévenu.

Alternatives écartées : une marge de deux jours, pour laisser plus de temps à une fusion en attente, qui raccourcit d'autant la vie du pod ; un pod qui n'expire pas tant qu'un travail est en cours, qui demanderait de renouveler l'autorité ; une constante commune dans le dépôt, lue à la construction par le back end et par l'image, qui diverge quand l'image vient d'un autre commit ; remplacer le pod à chaud par une relance d'adr-030, impossible sans une session de l'utilisateur ; renouveler l'autorité dans le pod, qui demande au proxy et au superviseur un recouvrement de deux autorités ; une autorité longue, contraire à la durée courte d'adr-034.

[déclaré] Product owner d'agf-studio, 2026-11-25.

## Depuis

2026-11-25

## Décidé par

Product owner d'agf-studio, sur proposition de l'Architect
