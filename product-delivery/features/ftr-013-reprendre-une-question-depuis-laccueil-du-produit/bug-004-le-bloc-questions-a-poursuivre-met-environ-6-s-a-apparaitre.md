---
id: bug-004
type: bug
title: "Le bloc « Questions à poursuivre » met environ 6 s à apparaître sur l'accueil"
status: ready
template_version: 1
severity: P2
requirements: [req-037]
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# bug-004 · Le bloc « Questions à poursuivre » met environ 6 s à apparaître sur l'accueil

## Description

Sur l'accueil d'un espace (sc-002), le bloc « Questions à poursuivre » met environ 6 s à apparaître, alors que les autres lectures de l'accueil répondent en moins de 40 ms `[mesure]`.
Un product owner qui ouvre le produit attend la première invitation à reprendre le travail, qui est la raison d'être de l'accueil (req-082) ; le reste de la page est déjà là.
Attendu : le bloc n'allonge pas l'ouverture de l'accueil au-delà des seuils de req-037 `[hypothèse]`.
Sévérité P2 `[hypothèse]` : l'accueil reste utilisable pendant l'attente, les comptes et le filtre de statut étant indépendants (ftr-013), mais la première impression d'un nouvel utilisateur en souffre.

## Reproduction

1. Démarrer le back end sur le profil local avec un vault de plusieurs dizaines d'artefacts, puis ouvrir l'accueil d'un espace (sc-002).
2. Mesurer, appel à froid puis à chaud, la réponse de `GET /api/v1/vaults/{vault}/overview/resumption` et l'apparition du bloc « Questions à poursuivre ».
3. Obtenu : 5 848 ms pour la lecture de reprise, moins de 40 ms pour les autres appels mesurés `[mesure]` (revue du premier usage, back end du 2026-10-31, front `65ea5cb`). Attendu : une apparition qui respecte req-037 (`bug-004#c1`).

La mesure date de la revue du 2026-10-31 ; elle n'a pas été rejouée sur le `main` d'aujourd'hui. Le premier geste est de la rejouer : si elle ne se reproduit plus, le critère 3 s'applique.
Le délai de 10 s de l'exception d'adr-008 est une borne et non une cible : 6 s est dans cette borne, ce qui n'en fait pas un comportement voulu `[hypothèse]`.

## Hypothèse de cause

La lecture de reprise interroge la méthode type par type, un processus par type de question, derrière un limiteur partagé (adr-015, sty-076), ce qui coûte plus qu'une lecture du catalogue `[hypothèse]`.
Le coût peut aussi venir d'un premier appel à froid, que la revue n'a pas séparé d'un appel à chaud `[hypothèse]`.

## Critères d'acceptation

1. **Le comportement attendu est respecté**
   **Étant donné** l'accueil d'un espace dont le vault est celui de la reproduction
   **Quand** l'utilisateur l'ouvre, appel à froid et appel à chaud mesurés
   **Alors** le bloc « Questions à poursuivre » apparaît sans que l'ouverture de l'accueil dépasse les seuils de req-037, et un squelette tient sa place pendant l'attente
2. **Des tests couvrent la condition trouvée et corrigée**
   **Étant donné** la suite de tests
   **Quand** elle s'exécute
   **Alors** un test qui échoue avant la correction et passe après couvre le temps de la lecture de reprise sur un vault de la taille de la reproduction, et un test couvre le cas où la lecture dépasse son délai (état « indisponible » de ftr-013)
3. **Ou : aucun changement n'est nécessaire, preuve à l'appui**
   **Étant donné** la reproduction
   **Quand** elle est exécutée sur le code actuel
   **Alors** le bloc apparaît déjà dans les seuils de req-037, ou la mesure du 2026-10-31 était propre à ce jar, avec la mesure consignée dans une décision ; ce critère remplace 1 et 2

## Références

- req-037 — seuils de chargement d'une page `[hypothèse]`
- req-082, ftr-013, adr-008, adr-015 — la reprise et la borne de 10 s de la lecture
- src-014 (§ 5) — la mesure de 5 848 ms
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/method/HomeReadCoordinator.java — agrégation de la reprise, 8 fils et un délai `[observé]`
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/MethodQuestionReader.java — lecture des questions par la méthode `[observé]`

## Décisions

- **d1** · 2026-11-05 · Lignes de la porte ready confirmées après lecture indépendante du ticket : The reproduction can be followed by someone who was not in the conversation, with actual and expected values. | The cause hypothesis names where the defect likely lives and prescribes no fix. | `severity` is set, with a one-line reason in the body. | `requirements` lists the requirement(s) the bug breaks, or the description says the broken behaviour is not documented yet. | The acceptance criteria are runnable and include the tests-cover-the-fix criterion and the no-change-needed criterion.
  - Raison : lecture indépendante du ticket, critères observables, repository et rôle nommés
  - Décidé par : reviewer
- **d2** · 2026-11-05 · Passage au statut ready confirmé : La reproduction peut être suivie par quelqu'un qui n'était pas dans la conversation, avec les valeurs obtenues et attendues. ; L'hypothèse de cause nomme l'endroit où se trouve probablement le défaut et ne prescrit aucun correctif. ; La sévérité (`severity`) est renseignée, avec une raison en une ligne dans le corps. ; Le champ `requirements` liste le ou les requirements que le bug casse, ou la description dit que le comportement cassé n'est pas encore documenté. ; Les critères d'acceptation sont exécutables et incluent le critère que les tests couvrent le correctif et le critère qu'aucun changement n'est nécessaire.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
