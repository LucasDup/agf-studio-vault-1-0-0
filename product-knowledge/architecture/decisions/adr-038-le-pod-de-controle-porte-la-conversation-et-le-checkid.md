---
id: adr-038
type: adr
title: "Le Job de contrôle, son pod et son secret portent la conversation et le checkId, jamais le requestId de la fusion"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-25
decided_by: Product owner d'agf-studio
---

# adr-038 · Le Job de contrôle, son pod et son secret portent la conversation et le checkId, jamais le requestId de la fusion

## Porte sur

agf-studio-back (gabarit du Job de contrôle, garde d'adr-033, service de conversation, réconciliateur) ; profil partagé, et profil local sur kind (adr-036) ; cap-super-agent ; adr-032, adr-028, adr-033, adr-030, adr-037

## Empêche

Deux gabarits du Job de contrôle qui l'étiquettent différemment, l'un par le `requestId` comme le demande adr-032, l'autre par le `checkId` seul comme le permet la liste fermée des entrées d'adr-033, et un réconciliateur qui ramasse selon l'un quand le gabarit pose l'autre. Un texte envoyé par le client, le `requestId` d'une opération de fusion (adr-028), qui entre dans une étiquette. Un réconciliateur qui supprime le Job d'un contrôle vivant parce que l'opération n'a pas encore écrit son `checkId`, ou qui garde celui d'un contrôle abandonné parce qu'elle le nomme encore.

## Règle

**Étiquettes.** Le back end pose sur le Job de contrôle, le gabarit de son pod et son secret les mêmes étiquettes, et ne pose qu'elles : `agf.io/role=check`, `application_code: agf`, `agf.io/conversation` (l'identifiant de la conversation) et `agf.io/check` (le `checkId`) ; les étiquettes qu'ajoute le contrôleur de Job (`batch.kubernetes.io/…`) n'en sont pas. Le `requestId` de l'opération de fusion, envoyé par le client (adr-028), n'entre ni dans un nom, ni dans une étiquette, ni dans une annotation, ni dans une variable du Job, de son pod ou de son secret. Le test par propriétés des gabarits (adr-033) vérifie cet ensemble exact de clés sur les trois documents que rend la garde.

**`checkId` courant.** Avant d'ordonner la préparation (adr-032), donc avant que le Job existe, le service de conversation écrit le `checkId` du contrôle dans l'opération de fusion en cours de l'agrégat, à condition que le jeton de clôture du verrou de conversation qu'il tient n'ait pas changé (adr-028, son seul écrivain) ; un ancien propriétaire clos par `fence` ne peut donc plus l'écrire. Toute nouvelle préparation le remplace, qu'elle suive un `fence`, une reprise de contrôle bloqué ou un push rejeté. Un seul `checkId` est courant par opération.

**Ramassage.** Le réconciliateur fait lister les Jobs de contrôle par l'adaptateur d'adr-037, sélecteur `agf.io/role=check,application_code=agf` (droit `list` d'adr-033), avant de lire les agrégats ; seule une liste réussie au sens de son « Suivi des pods » (lecture cohérente, réponse `200` complète) fonde un ramassage, et son faux serveur rejoue cet appel. Il ne ramasse que les Jobs dont le `checkId` n'est le `checkId` courant d'aucune opération en cours, ou dont l'étiquette `agf.io/check` manque ou n'est pas un UUID ; il les supprime selon adr-037 (`propagationPolicy: Foreground`).

### Ce que cet adr change dans `adr-032`, `adr-028` et `adr-037`, qui restent `accepted` pour le reste

Selon architecture#d122 :

- `adr-032`, « Le contrôle avant fusion sur EKS : un Job par contrôle », puce « Le Job » : « le gabarit du pod porte `agf.io/role=check`, `application_code: agf`, l'identifiant de la conversation et le `requestId` » devient la règle « Étiquettes » ci-dessus.
- `adr-032`, « Le contrôle avant fusion sur EKS : un Job par contrôle », puce « Fin et reprise » : « Le réconciliateur ramasse, par leurs étiquettes, les Jobs de contrôle qu'aucune opération en cours ne nomme » se lit avec les règles « `checkId` courant » et « Ramassage » ci-dessus.
- `adr-028`, « Les opérations durables et les verrous » : « l'opération de fusion en cours (`requestId`, têtes attendues, phase dont `attente-utilisateur` avec la tête de `main` vue, SHA résultants, table ancien SHA → nouveau SHA) » porte aussi le `checkId` courant.
- `adr-032`, « Ce que cet adr change dans `adr-028`, `adr-025` et `adr-030` », pour adr-030 « Le réconciliateur » : « Ramasser par labels les Jobs qu'aucun agrégat ni aucune opération en cours ne nomme » se lit, pour les Jobs de contrôle, avec la règle « Ramassage » ci-dessus.
- `adr-037`, « Pourquoi » : « L'adaptateur fait six appels (créer un Job, créer un secret, lire un Job, lister les pods par étiquette, lire un journal, supprimer un Job) » compte aussi la liste des Jobs de contrôle par étiquette, soumise aux mêmes règles de liste.

Hors ces phrases, adr-032 et adr-028 restent en vigueur en entier, lus avec les adrs qui les modifient déjà (adr-033, adr-034, adr-036, adr-037).

## Pourquoi

adr-033 ferme la liste des entrées d'un gabarit (identifiant de la conversation, génération, `checkId`, SHA, origines, version de la méthode, secrets) et y refuse tout autre texte venu d'un utilisateur ; sa section sur adr-032 ne traite pas cette phrase, d'où la contradiction. Le `checkId` est déjà une entrée admise, une par contrôle, et nomme déjà le Job (`check-<checkId>`). Le `requestId` de la fusion est la clé d'idempotence qu'envoie le client (adr-028) ; une même opération enchaîne plusieurs contrôles, il est donc moins précis, et le faire entrer demanderait un motif de plus dans la liste d'adr-033. Écrire le `checkId` courant avant la création du Job, et lister les Jobs avant les agrégats, ferme la fenêtre où un Job vivant n'est encore nommé par aucune opération.

Alternatives écartées : ajouter le `requestId` à la liste d'adr-033 avec un motif strict, qui fait entrer un texte du client dans une étiquette pour un ramassage que le `checkId` assure déjà ; remplacer adr-032 par un adr court, qui le ferait passer `superseded` alors que presque tout son texte reste en vigueur et cité ; remplacer adr-033, qui réécrit une longue exception pour une phrase.

[déclaré] Product owner d'agf-studio, 2026-11-25 : le `checkId` seul, sous la forme d'architecture#d122. [observé] Le back end tire un `checkId` (UUID) à chaque préparation (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeConversations.java`, `main`) ; le gabarit du plan 05 pose `agf.io/conversation` et `agf.io/check` sur le Job, le pod et le secret (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/kubernetes/CheckJobTemplate.java` et `PodDocuments.java`, branche `build/kind-m2-templates`, commit `f3b84fb`). Dans le code, le `requestId` de l'ordre de préparation envoyé à l'auxiliaire est le `checkId` : c'est le `requestId` de la fusion, et lui seul, qui reste hors des gabarits.

## Depuis

2026-11-25

## Décidé par

Product owner d'agf-studio, sur proposition de l'Architect
