# Les statuts de la livraison : feature, story, spike, bug

Ces artefacts suivent le travail en cours.
Ils vivent dans `product-delivery/`, dans le dossier de leur feature ou dans `backlog/`.
Le PM est responsable des features, le Business Analyst des tickets (story, spike, bug).
Pour la liste complète des gates de chaque statut, voir `cycles-de-vie.md` ; pour les liens avec les autres artefacts, voir `liens-artefacts.md`.

## Feature

Une feature est l'unité de changement : elle regroupe les requirements choisis pour la livraison, dit pourquoi et quel résultat on attend.
Elle ne copie pas les requirements : ce sont eux qui la nomment dans leur champ `features`.

| Statut | Ce que ça veut dire | Ce qui la fait passer |
|---|---|---|
| `draft` | La feature s'écrit. | Création, par le PM. |
| `validated` | Elle est assez précise pour être découpée : 3 à 6 contrôles « terminé quand », au moins une ligne « hors périmètre », la checklist validée, au moins un requirement `proposed` qui la nomme, aucun texte à remplacer, une chasse aux cas limites faite, aucune question bloquante. Les ADR qu'elle cite sont `accepted` (ou `proposed` avec le verdict de la revue). | Le PM, après validation. L'Architect relit aussi quand elle touche l'architecture. |
| `ready` | Elle est découpée en stories (le script le vérifie) et acceptée pour le build : son verdict est `acceptée`. Chaque changement cassant d'interface a une décision qui nomme l'interface. Chaque critère d'acceptation de ses requirements `proposed` est cité par au moins une story. | Le découpage du Business Analyst, puis le verdict du PM. Quand le PM accepte, toutes ses stories `draft` passent `ready` avec elle, en une seule confirmation. |
| `in-progress` | Le travail a commencé : au moins une story ou un spike est `in-progress` ou `done`. | Le PM, ou le workflow, une fois qu'un ticket a démarré. Les features de `depends_on` sont `done`. |
| `done` | Tout est livré : chaque ticket du dossier est `done` ou `dropped`, chaque requirement qui la nomme (dans son slice) est `active` (un requirement `retired` ne compte pas), les features de `depends_on` sont `done`, les décisions qui valent pour tout le produit sont reportées (PRD ou ADR), aucune question n'est ouverte. | Le PM, sur demande. |
| `dropped` | Abandonnée, avec la raison dans une décision. Statut final. | Le PM ; les requirements que seule cette feature mettait en œuvre sont retirés par le skill capability. |

```text
draft ──► validated ──► ready ──► in-progress ──► done

retours permis : validated ──► draft
                 ready ──► validated
                 ready ──► draft

abandon : draft, validated, ready ou in-progress ──► dropped
```

- Quand les requirements d'une feature `ready` changent, elle repasse `draft`, avec la raison notée, et ses stories `ready` repassent `draft` avec elle.
  C'est refusé tant qu'une story est `in-progress`, `blocked` ou `done`.
- Une feature qui change une interface le dit dans son tableau « Évolutions d'interface » ; le Developer, l'UX Designer, le PM et l'Architect confirment chaque évolution avant qu'elle soit `ready`.
- Un outcome n'est jamais obligatoire pour passer un de ces statuts.

## Story, spike et bug

Les trois ont les mêmes statuts et le même skill.
Une story est une tranche qu'une session peut planifier et finir, un spike une question à trancher dans un temps limité, un bug un comportement qui s'écarte de ce qui est voulu.

| Statut | Ce que ça veut dire | Ce qui le fait passer |
|---|---|---|
| `draft` | Le ticket s'écrit. | Création, par le Business Analyst. |
| `ready` | Le ticket peut démarrer : son titre dit ce qui existe une fois fini, ses critères d'acceptation sont vérifiables, aucune question n'est ouverte, chaque référence se résout. | Une story d'une feature passe `ready` avec la feature, quand le PM l'accepte (la feature doit être `ready` ou `in-progress`, verdict `acceptée`). Une story ajoutée ensuite, un spike ou un bug hors feature passe `ready` seul, après revue avec l'utilisateur. |
| `in-progress` | Le travail a commencé. | Le Business Analyst, quand chaque ticket de `depends_on` est `done` ou `in-progress`. |
| `blocked` | Le ticket déjà démarré ne peut pas continuer : une question ouverte et bloquante dit ce qui le bloque et qui peut la lever. | Le Business Analyst, depuis `in-progress` seulement, après avoir noté la question bloquante. Le ticket repart (`ready` ou `in-progress`) quand elle est réglée. |
| `done` | Chaque critère a été vérifié, ou une exception acceptée est enregistrée ; chaque ticket de `depends_on` est `done` ; aucune question n'est ouverte. | Le Business Analyst. |
| `dropped` | Retiré (de la feature, ne sera pas corrigé, doublon), avec la raison dans une décision. Statut final. | Le Business Analyst. |

Pour savoir quoi faire, `agf-method tickets next` range les tickets en groupes : `ready_to_start` (à démarrer), `in_progress` (déjà en cours), `blocked` (`ready`, mais un prérequis n'a pas démarré), `draft` (pas encore `ready`, chacun avec ce qui l'en sépare) et `on_hold` (statut `blocked`, chacun avec sa question bloquante).

```text
draft ──► ready ──► in-progress ──► done

retours permis : ready ──► draft
                 in-progress ──► ready
                 blocked ──► ready ou in-progress

blocage : in-progress ──► blocked

abandon : draft, ready, in-progress ou blocked ──► dropped
```

Ce qui empêche un ticket d'être `ready` :

- une question ouverte ;
- un requirement cité dont la provenance n'est pas vérifiée : une personne confirme d'abord le comportement ;
- un ADR remplacé cité dans ses critères ou ses références : c'est une erreur pour un ticket `ready`, `in-progress` ou `blocked`.

Un ticket `ready` qui dépend d'un ticket encore `draft` est seulement signalé, pas bloqué ; c'est au démarrage que les prérequis doivent être `done` ou `in-progress`.

Chaque type a ses gates propres pour passer `ready` et `done` :

- **story** : au moins un requirement cité, ou une décision en vigueur qui dit pourquoi elle ne concerne que la livraison (migration, drapeau, mise en place) ; au moins un critère cité ou écrit, chaque critère cité se résout dans un requirement et est copié sous sa puce, copie figée à l'écriture de la story ;
- **spike** : la question, qui attend la réponse, une durée limitée et ce à quoi ressemble une réponse suffisante ; il est `done` quand la réponse est enregistrée là où les tickets en attente la trouvent (un ADR ou une décision) et acceptée par les rôles concernés ;
- **bug** : une reproduction que quelqu'un d'extérieur peut suivre, une hypothèse de cause sans correctif, une sévérité ; il est `done` quand le correctif est couvert par les tests et qu'aucun autre changement n'est nécessaire, ou quand la preuve de l'exception est enregistrée dans une décision.

Le statut d'un requirement dépend des tickets : il passe `active` quand tous ses critères d'acceptation sont cités par des tickets `done` (voir `statuts-specification.md`).
Un ticket qui cite un requirement remplacé est signalé, jamais bloqué.
