---
id: sty-150
type: story
title: "Une clé d'artefact est valide quand elle correspond au motif d'un type de la méthode installée"
status: draft
template_version: 4
requirements: [req-016, req-020, req-022, req-024, req-025, req-082]
depends_on: [sty-149]
role: builder
repositories: [agf-studio-back]
---

# sty-150 · Une clé d'artefact est valide quand elle correspond au motif d'un type de la méthode installée

## Description

Le back end valide une clé d'artefact contre les motifs des types de la méthode installée, en tout point où il la contrôle, après un contrôle lexical qui passe avant tout processus, sans plus porter d'expression écrite avec chaque préfixe (req-016, req-020, req-022, req-024, req-025, req-082, adr-031).

## Critères d'acceptation

- `req-016#ac1` « La page de l'artefact s'affiche »
- `req-016#ac3` « Un document vivant sans ID »
- `req-020#ac1` « Les artefacts visés sont listés »
- `req-022#ac1` « L'artefact et ses voisins »
- `req-024#ac1` « Les modifications de l'artefact »
- `req-025#ac1` « Les passages ajoutés et retirés se voient »
- `req-082#ac1` « Reprendre une question ouverte »
  Comportement conservé tel quel pour les types dont la clé est celle de la méthode.

1. **La même clé reçoit le même verdict partout** (`sty-150#c1`)
   **Étant donné** une méthode dont le registre a un type `outcome` de motif `^out-\d{3,}$`, et la clé `out-001`, que l'ancienne expression ne connaissait pas, puis la clé `zzz-001`, dont aucun motif du registre ne correspond
   **Quand** chaque clé passe par le détail, le graphe, l'historique, les liens, le diff, la reprise du travail, la conversation locale et le runtime
   **Alors** `out-001` est acceptée partout et la lecture continue : un artefact absent reste introuvable, une forme valide ne prouve pas l'existence
   **Et** `zzz-001` est refusée partout comme clé invalide, avec la réponse « Clé invalide » que les routes d'artefact donnent aujourd'hui
2. **Le contrôle lexical passe avant tout processus** (`sty-150#c2`)
   **Étant donné** une clé qui ne correspond pas à `[a-z][a-z0-9-]{0,127}` : une majuscule, une traversée de chemin, une option commençant par un tiret, ou 129 caractères
   **Quand** elle est contrôlée
   **Alors** elle est refusée comme clé invalide
   **Et** aucun processus de la méthode n'a été lancé, pas même pour lire le registre
3. **Un registre indisponible n'est ni accepté ni refusé** (`sty-150#c3`)
   **Étant donné** une clé lexicalement correcte et un registre indisponible (méthode plus ancienne que la 0.13.0 ou forme refusée)
   **Quand** elle est contrôlée
   **Alors** la réponse est « indisponible », avec la cause du registre
   **Et** la clé n'est jamais jugée valide par un repli permissif, ni jugée invalide à cause de l'indisponibilité

## Limites

- À ne pas modifier : les formes de clé qu'adr-015 donne en exemple (`cap-administration`, `sc-002`, `req-082`, `architecture`), qui restent valides avec la méthode 0.14.0 ; une forme valide ne prouve pas l'existence.
- À ne pas modifier : le fichier de contrat de l'API et ses schémas de clé, ainsi que les listes de types du contrat (`knowledgeType`, lignes de progression) : ils relèvent de la vague du contrat.
- À ne pas modifier : la version acceptée de la méthode et le registre eux-mêmes (sty-149), les échéances et le limiteur.

## Références

- adr-031 — la règle des clés et le contrôle lexical ; la story ne démarre qu'avec adr-031 `accepted`
- adr-015 — validation des arguments avant tout processus, un seul validateur
- adr-012 — le domaine ne dépend d'aucun framework
- sty-149 — le registre de la méthode par vault, dont cette story lit les motifs
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/model/ArtifactKey.java` — l'expression avec chaque préfixe et ses dix appelants
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/MethodQuestionReader.java` — `keyMatchesType`, le tableau type vers préfixe, et l'un des dix appelants
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/runtime/journal/Journal.java` — le contrôle lexical `[a-z][a-z0-9-]{0,127}` déjà employé
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/OpenApiContractTest.java` — le test qui compare les motifs de clé du contrat à `ArtifactKey`

## Décisions

- **d1** · 2026-11-11 · [déclaré] Les listes propres au contrat, dont le motif de clé, deviennent des chaînes ouvertes validées contre la méthode (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Des chaînes ouvertes, validées contre la méthode »). Ici : une clé est valide quand elle correspond au motif d'un type de la méthode installée ; le contrat lui-même est changé par la story du contrat, pas par celle-ci.
  - Raison : Décision D10 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; le texte est dans adr-031.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-11 · [déclaré] La spécification vit dans des stories du backlog, les fichiers de changement de contrat s'ajoutant sous les features qui les possèdent (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Des stories du backlog, des fichiers de changement ajoutés sous les features propriétaires »). Cette story est donc au backlog ; elle ne change aucun contrat.
  - Raison : Décision Q14 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation).
  - Décidé par : product owner d'agf-studio

## Questions ouvertes

- **q1** · 2026-11-11 · open · Que vérifie `OpenApiContractTest` (il compare les motifs de clé du contrat à `ArtifactKey.PATTERN`) quand la constante disparaît avec cette story, alors que le contrat ne change qu'avec la story du contrat ? Le plan range ce test parmi ceux dont le sens change, sans dire dans quelle story. Sans réponse, la construction de cette story casse, ou le test est changé hors de son périmètre.
  - Posée par : exécution headless
  - Responsable : analyst
  - Bloquante : oui
- **q2** · 2026-11-11 · open · Par quel port la couche application atteint-elle le registre de la méthode, quand `ArtifactKey` (domaine) et `requireValid` (appelé par cinq services de l'application) ne dépendent aujourd'hui d'aucune infrastructure (adr-012) ? Le plan dit que la clé est validée contre les motifs du registre, pas où vit ce contrôle.
  - Posée par : exécution headless
  - Responsable : architect
  - Bloquante : non
- **q3** · 2026-11-11 · open · Le contrôle lexical `[a-z][a-z0-9-]{0,127}` refuse une clé de plus de 128 caractères, alors que le motif d'une capability de la méthode (`^cap-[a-z][a-z0-9]*(?:-[a-z0-9]+)*$`) n'a pas de borne de longueur : le plan prend cette borne dans le journal du runtime, sans dire qu'elle convient aux clés de la méthode. Est-ce acceptable, ou la borne vient-elle de la méthode ?
  - Posée par : exécution headless
  - Responsable : architect
  - Bloquante : non
