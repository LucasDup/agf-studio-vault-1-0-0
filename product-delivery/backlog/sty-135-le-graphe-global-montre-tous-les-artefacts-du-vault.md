---
id: sty-135
type: story
title: "Le graphe global montre tous les artefacts du vault et ouvre l'un d'eux"
status: done
template_version: 1
requirements: [req-023]
depends_on: []
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-135 · Le graphe global montre tous les artefacts du vault et ouvre l'un d'eux

## Description

Sur le profil local, le membre voit tous les artefacts du vault et tous les liens de frontmatter dans un seul graphe, et ouvre un artefact depuis son point (req-023) ; cette tranche lit le vault une fois, de façon synchrone, et laisse intacte la tranche partagée de ftr-016 (contrat asynchrone, projection temporaire).

## Critères d'acceptation

- `req-023#ac1` « Un point par artefact, un trait par lien »
- `req-023#ac2` « Un artefact sans lien »
- `req-023#ac3` « Aller à un artefact »
- `req-023#ac4` « Un lien vers un ID absent du vault `[hypothèse]` »
- `req-023#ac5` « Deux champs qui lient la même paire »
- `req-023#ac6` « Un vault sans artefact »
- `req-023#ac7` « Une lecture indisponible ne devient pas un graphe vide »
- `req-023#ac9` « Une réponse ancienne ne remplace pas le vault courant »
- `req-023#ac10` « Deux artefacts qui se citent l'un l'autre »
- `req-023#ac11` « Un artefact qui se cite lui-même »
- `req-023#ac12` « Une citation dans le corps n'est pas un lien »

Le critère ac8 (droits de la tranche partagée) n'est pas livré par cette tranche.

1. **Une lecture synchrone du vault entier** (`sty-135#c1`)
   **Étant donné** un vault ouvert sur le profil local
   **Quand** le front demande `GET /api/v1/vaults/{vault}/graph`
   **Alors** la réponse `{data: {revision, nodes, edges}}` contient un nœud par artefact (`key`, `type`, `title`, `status`, `family`, `missing`) et un trait par paire orientée de liens de frontmatter (`source`, `target`, `fields` triés et dédoublonnés), nœuds triés par clé, traits par source puis cible, en une seule révision du clone de lecture
   **Et** une lecture qui échoue ou dépasse son délai répond 503 `vault-graph-unavailable` avec `Retry-After`, jamais un graphe partiel
2. **Le graphe se parcourt au clavier et se lit en texte** (`sty-135#c2`)
   **Étant donné** le graphe affiché
   **Quand** le membre tabule
   **Alors** chaque point reçoit le focus avec le nom de son artefact, Entrée l'ouvre
   **Et** un complément textuel replié liste chaque artefact avec ses liens

## À préserver

- À ne pas modifier : le graphe local d'un artefact (req-022) ; le contrat asynchrone `vault-graph.yaml` de ftr-016, non réalisé par cette tranche.
- Aucun filtre par type ou statut (req-023, hors périmètre).

## Références

- sc-008, design#d22 (cercles, déplacement, zoom, recentrage, connexions au survol), ftr-016#d4, adr-015, adr-016, cap-navigation#d1
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/GetArtifactGraphService.java` — la lecture du graphe local
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/AgfMethodProgressReader.java` — `links artefacts` et `links graph` sous le limiteur
- `agf-studio-front:src/app/artifacts/artifact-local-graph.component.ts` — les interactions du graphe local

## Décisions

- **d1** · 2026-11-06 · [hypothèse] La lecture est synchrone et sert la route `vaults/:vault/graph` du front, avec `GET /api/v1/vaults/{vault}/graph` côté back, selon ftr-016#d4 ; le contrat asynchrone de ftr-016 n'est pas réalisé par cette tranche.
  - Raison : Le coordinateur fixe la route et la forme de la lecture pour les deux builders, back et front.
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d2** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst, sous délégation du product owner, 2026-11-06
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d3** · 2026-11-06 · Preuve de clôture de sty-135. Back, merge `4152bf1` : `GET /api/v1/vaults/{vault}/graph`, adaptateur sur `links artefacts` et `links graph` dans une même révision sous le limiteur, budget de 6 s, 503 `vault-graph-unavailable` avec `Retry-After`, opération de contrat `getVaultGraph` ; `ci/unit` : Tests run 1935, Failures 1, Errors 0, Skipped 23, l'unique échec étant `LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse` (bug-007) ; `ci/build` 0 ; revue R5b : merge (P2 : le chemin 503 journalise les refus du limiteur en ERROR sans limitation de débit ; la branche file pleine n'est pas testée). Vault réel par la projection de l'adaptateur : 412 nœuds, 0 manquant, 748 arêtes, 33 ms. Front, merge `4eb0ce7` : route `vaults/:vault/graph`, lien dans le rail, disposition Fruchterman-Reingold déterministe (300 itérations sur 1200×800, environ 90 ms pour 400 nœuds et 750 liens), nœuds isolés sur les anneaux extérieurs, gestes du graphe local, parcours au clavier, complément textuel ; revue R5f : merge. [hypothèse] req-023#ac8 (droits) relève de la tranche partagée ; le magasin de gel archunit du back a reçu les lignes du nouveau service sous la même exception que le service du graphe local. Suites : code des gestes dupliqué du graphe local (extraction au prochain passage sur ce graphe) ; pas de titre de route du shell sur la route du graphe ; `Retry-After` non utilisé par le front ; le 503 n'a pas de ligne de journal pour un refus du limiteur ; `ci/contract` demande `yq` sur ce Mac.
  - Raison : Les critères de la story sont tenus par les tests des deux branches et par les revues R5b et R5f ; l'échec de ci/unit est le défaut connu bug-007, étranger à cette tranche.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d4** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
