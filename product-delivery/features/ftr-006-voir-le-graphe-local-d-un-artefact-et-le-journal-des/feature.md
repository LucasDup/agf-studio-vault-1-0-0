---
id: ftr-006
type: feature
title: "Voir le graphe local d'un artefact et le journal des décisions"
status: done
opportunity: null
budget_days: null
template_version: 8
slice: null
outcomes: []
depends_on: [ftr-003]
---

# ftr-006 · Voir le graphe local d'un artefact et le journal des décisions

## Pourquoi

Le product owner d'agf-studio a avancé le graphe local et le journal des décisions dans la tranche locale le 2026-10-22 (`prd#d41`, `ftr-006#d5`) `[déclaré]` : les deux ne font que lire le vault, sans connexion ni serveur, et la factory a besoin de travail prêt pendant que la tranche partagée attend ses décisions.
Les product owners et les business analysts de l'équipe d'agf-studio sont concernés : ils lisent aujourd'hui les liens d'un artefact en deux listes (`ftr-003`) et ne retrouvent une décision remplacée qu'en ouvrant les fichiers de `product-delivery/history/` à la main `[observé]` (`jrn-008`).
La feature prolonge ce que `ftr-003` a construit (page d'un artefact, liens sortants et entrants, historique), d'où sa dépendance.

## Résultat attendu

Un product owner qui lit un artefact voit d'un coup d'œil à quoi il est relié et y passe en un geste, et il retrouve dans un seul écran pourquoi le produit a pris chacune de ses décisions, y compris celles qui ont été remplacées.

Aucun KPI : la feature rend l'espace plus lisible sans déplacer elle-même `out-001`, qui compte les utilisateurs actifs avec un agent `[hypothèse]`.

## Solution

**Dans le périmètre**

- Le graphe local à côté de la page d'un artefact, dans le panneau latéral (`sc-005`) : l'artefact, ses voisins directs dans les deux sens, l'accès à un voisin (`cap-navigation`, `req-022`).
- Le journal des décisions de l'espace (`sc-007`), ouvert depuis la navigation : les décisions et les questions encore dans les artefacts et celles de l'historique, de la plus récente à la plus ancienne, et l'accès à l'artefact d'origine d'une entrée (`cap-historique`, `req-026`).

**Exclu**

- Le graphe global de tous les artefacts (`req-023`, `sc-008`) : il reste dans la tranche partagée (`prd#d41`).
- Le graphe du code relié à celui de la connaissance (`opp-024`).
- Les voisins des voisins dans le graphe local (`req-022`, hors périmètre).
- Le filtre et la recherche dans le journal des décisions : le journal liste toutes les entrées `[hypothèse]`.
- Écrire, corriger ou répondre à une décision ou à une question depuis le journal : il se lit seulement ; écrire reste aux agents (`ftr-002`).

**Contraintes et pièges**

- Le vault se lit par les scripts d'agf-method (`prd#d5`, `adr-015`) : les liens par `links.py`, une entrée par `links.py resolve`. Aucun script ne liste encore toutes les entrées d'un vault : la lecture du journal qui s'en passe est provisoire au sens d'`adr-015`, nommée telle dans le code, et la lacune est remontée à agf-method (`req-026`, hors périmètre ; `adr-016`).
- Une date s'affiche en JJ/MM/AAAA, comme partout dans l'interface (`experience#d7`).
- Accessibilité : `req-038` ; le graphe local se parcourt au clavier, et les listes de liens de `sc-005` en restent l'équivalent texte.

## Évolutions d'interface

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| `artifact-graph` | `artifact-graph.yaml` | compatible | sty-058 |
| `decision-log` | `decision-log.yaml` | compatible | sty-059 |

## Terminé quand

1. Sur la page d'un artefact relié dans les deux sens, le graphe local montre l'artefact et ses voisins directs, chaque trait dans le sens du lien, un seul trait par paire et par sens, deux traits opposés quand deux artefacts se citent, et choisir un voisin à la souris ou au clavier ouvre sa page (`req-022#ac1`, `req-022#ac2`, `req-022#ac5`, `req-022#ac7`, `req-022#ac8`).
2. Un artefact sans lien montre un seul point, un lien vers soi-même n'ajoute rien, un lien vers un ID absent du vault montre un point « introuvable » qui ne quitte pas la page, et une lecture des liens qui échoue est dite indisponible au lieu d'un graphe à un seul point (`req-022#ac3`, `req-022#ac4`, `req-022#ac6`, `req-022#ac9`, `req-022#ac10`).
3. Le journal des décisions du vault d'agf-studio liste ses entrées de la plus récente à la plus ancienne, dates en JJ/MM/AAAA ; la ligne de `prd#d41`, encore dans le PRD, dit qu'elle remplace `prd#d40`, et la ligne de `prd#d40` montre la raison `replaced` (`req-026#ac1`, `req-026#ac2`, `req-026#ac5`, `req-026#ac12`).
4. Une question `answered`, `dropped` ou `moved` montre son état, une question `moved` sa destination ; une entrée sans date montre une date « inconnue » et se range après les entrées datées, une entrée sans rôle montre un rôle « inconnu » ; un vault sans entrée dit que le journal est vide, et une lecture qui échoue est dite indisponible, jamais vide (`req-026#ac3`, `req-026#ac4`, `req-026#ac6`, `req-026#ac8`, `req-026#ac9`, `req-026#ac10`).
5. Depuis une entrée du journal, choisir son artefact d'origine ouvre sa page, et une origine qui n'existe plus est marquée introuvable, sans lien (`req-026#ac7`, `req-026#ac11`).

## Hypothèses

- Le graphe local montre tous les voisins directs, sans plafond, même pour un artefact très relié comme le PRD [hypothèse].
- Le journal des décisions montre toutes les entrées du vault en une liste, sans pagination ni filtre [hypothèse].

## Décisions

- **d1** · 2026-10-22 · Revue d’architecture de ftr-006 : conforme. Les contrats artifact-graph et decision-log sont des routes nouvelles, compatibles, aux noms et emplacements de la section « Contrats » de l’architecture ; la lecture des liens passe par links.py (adr-015, adr-016), le journal suit adr-016, les erreurs le schéma Problem (adr-004) et les délais adr-015. La lecture du journal est provisoire au sens d’adr-015, nommée telle dans le code. architecture#q21 (bibliothèque de graphe) ne bloque pas le découpage : la story du graphe local la tranche, ou un spike si le découpage le juge utile.
  - Raison : Le graphe local réutilise la lecture des liens de ftr-003 ; le lien d’un graphe porte la liste de ses champs (req-022#ac5), ce qui précise « champ » de la section « Contrats » sans la contredire ; aucun script d’agf-method ne liste les entrées d’un vault, la lacune est à remonter à agf-method (req-026, hors périmètre).
  - Alternatives écartées : Rendre l’indisponibilité du graphe par une réponse 200, comme artifact-links : écarté, la page garde son corps puisque le graphe est une route à part, et la règle commune des routes de lecture (503 avec Retry-After) suffit. Paginer le journal : reporté, la tranche locale n’a qu’un vault [hypothèse].
  - Décidé par : Architect (agf-architecture, séance du product owner d’agf-studio)
- **d3** · 2026-10-22 · Revue cas limites (edge-case-hunter) de ftr-006, req-022 et req-026 : mince avant correction, correcte après. 12 constats, dont 2 élevés, tous corrigés sauf un reporté : req-022 gagne ac8 (citation réciproque), ac9 (lien vers soi-même) et ac10 (point introuvable choisi) ; req-026 gagne ac9 (destination d’une question moved), ac10 (entrée sans date ou sans rôle), ac11 (origine disparue) et ac12 (même ID sur plusieurs lignes), et ac5 passe en JJ/MM/AAAA ; le contrat decision-log reprend toutes les raisons d’historique de la méthode, ajoute movedTo et originMissing et départage les dates égales ; le contrat artifact-graph accepte les clés d’écran et de capability (sc-005, cap-navigation) ; « Terminé quand » 1 à 5 suivent. Reporté : la page d’un écran ou d’une capability, que le contrat artifact de ftr-003 refuse (ftr-006#q1).
  - Raison : Revue faite par un relecteur en contexte neuf ; les corrections restent dans le périmètre de la feature.
  - Décidé par : PM (agf-feature, séance du product owner d’agf-studio)
- **d4** · 2026-10-22 · Passage au statut validated confirmé : 3 à 6 contrôles « terminé quand » sont écrits, chacun observable sans ouvrir une story. ; Le périmètre a au moins une entrée sous « hors périmètre ». ; La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions ; l'architecte l'a aussi relue si elle touche l'architecture. ; Aucune question ouverte ne bloque le découpage en stories.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-10-22 · La feature groupe le graphe local (req-022) et le journal des décisions (req-026), et seulement eux ; ils sont de la tranche locale de prd#d41, qui remplace prd#d39 par prd#d40.
  - Raison : Reprend ftr-006#d2 sur la décision de tranche en vigueur : prd#d39 a été remplacée le jour même par prd#d40 puis prd#d41, qui gardent le graphe local et le journal dans la tranche locale et le graphe global (req-023) dans la tranche partagée. Choix d'origine du product owner [déclaré] (2026-10-22) : commencer par le graphe local, puis améliorer la capability.
  - Alternatives écartées : Ajouter le graphe global (req-023) : écarté, il reste dans la tranche partagée. Le graphe du code (opp-024) : reporté.
  - Remplace : ftr-006#d2
  - Décidé par : PM (agf-feature, séance du product owner d'agf-studio)
_5 décisions remplacées, voir l'historique._

- **d6** · 2026-10-22 · Découpage de ftr-006 en 7 stories : 2 stories de contrat (sty-058 artifact-graph, sty-059 decision-log), puis 5 stories de comportement. Tracer bullet : sty-060 (route du graphe local du back end) avec sty-061 (affichage dans le front). Séquence : sty-060 et sty-061 en parallèle (back et front), puis sty-062, sty-063 (journal, back) et sty-064 (écran du journal, front) ; sty-063 suit sty-062 (même zone). Aucun spike : la bibliothèque de graphe (architecture#q21) est tranchée dans sty-061, critère c2. Portée différée : graphe global, graphe du code, voisins des voisins, filtre du journal, écriture depuis le journal, comme dans la feature. Les repositories de rôle et de dépôt sont déduits de la feature et des repositories déclarés [hypothèse].
  - Raison : Une tranche par repository et par route ou écran permet de travailler en parallèle sans collision ; les stories de contrat passent avant, comme la règle du découpage le demande ; le journal est scindé car plus de 8 critères dépassent une session.
  - Décidé par : exécution headless
- **d7** · 2026-10-22 · Revue de conception de ftr-006 (Developer, UX Designer, Product Manager, Architect ; revue critique) : Verdict global : passable. Constats : élevée, sty-062#c1 exige une question ouverte dans la story, ce que la règle du done interdit ; moyenne, sty-058#q1, sty-061#q1 et sty-062#q1 gardent une hypothèse comme question ouverte, ce qui bloque ready (D110) ; moyenne, les contrats artifact-graph et decision-log et sty-060, sty-062 citent adr-015 pour la validation et les délais d'avant le regroupement ; moyenne, aucun critère ne vérifie l'entrée de navigation qui ouvre le journal (sc-007, sty-064) ; moyenne, ftr-006#q1 reste ouverte et laisse req-022#ac2 sans issue pour un voisin écran ou capability ; faible, sc-007#st5 dit « inconnu » pour la date là où req-026#ac10 dit « inconnue » ; faible, req-026 « Hors périmètre » ne liste que trois raisons d'historique sur six. Tous reportés au tour de correction ; aucun ignoré.
  - Raison : Revue faite sur la feature, ses deux contrats, req-022, req-026, sc-005, sc-007 et les stories sty-058 à sty-064 ; le découpage couvre tous les critères, mais une story contredit la règle du done et trois stories ne peuvent pas passer ready en l'état.
  - Décidé par : reviewer
- **d8** · 2026-10-22 · The breakdown workflow has cut the feature's stories.
  - Raison : Les stories sty-058 à sty-064 existent, les deux stories de contrat passent avant, et la couverture de req-022 et req-026 est complète (transition.py, ligne script réussie).
  - Décidé par : reviewer
- **d11** · 2026-10-22 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque évolution de contrat de « Évolutions de contrat » est confirmée par le Developer, le UX designer, le PM et l'Architect, et chaque confirmation est enregistrée dans les décisions. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par product
  - Décidé par : product
- **d12** · 2026-10-22 · Revue de conception de ftr-006 (Developer, UX Designer, Product Manager, Architect ; revue critique), nouvelle passe sur la feature déjà ready. Verdict global : bon. Dimensions : Developer correcte ; UX Designer mince ; Product Manager correcte ; Architect correcte. Les constats de ftr-006#d7 sont corrigés (sty-062#c1 sans question ouverte, hypothèses de sty-058, sty-061 et sty-062 gardées en décisions, critère sty-064#c2 de l'entrée de navigation, comportement d'un voisin sc- ou cap- en sty-061#c3). Constats : moyenne, ftr-010 (validated après ftr-006) dit que les écrans de ftr-006 adoptent le bandeau et les tokens à leur construction sans story de ftr-010 [hypothèse], mais ni sty-061 ni sty-064 ne citent req-068, req-069 ou le design de ftr-010, et sty-064 interdit de modifier la navigation existante ; correction : ajouter la référence au design et aux tokens dans sty-061 et sty-064, ou une dépendance aux stories de ftr-010. Moyenne, ftr-006#q1 reste ouverte : « Terminé quand » 1 (req-022#ac2) n'ouvre pas la page d'un voisin écran ou capability, sty-061#d3 le contourne en attendant l'architecte ; correction : l'architecte tranche q1. Faible, sty-062 cite « adr-015 — délais » sans dire la règle. Tous reportés au tour de correction ; aucun ignoré.
  - Raison : Lecture de la feature, de son historique, de sty-061, sty-062, sty-064, de ftr-010, req-074 et de l'architecture ; transition.py ne renvoie aucune ligne [review] à confirmer (feature et stories déjà ready).
  - Décidé par : reviewer
- **d14** · 2026-10-23 · Les fichiers de contrat artifact-graph.yaml et decision-log.yaml deviennent des fichiers partiels : ils ne gardent que `paths` et `components`, sans `openapi` ni `info`, chaque valeur inchangée. Le back end sert un seul contrat contracts/openapi.yaml, et les deux lignes de « Évolutions de contrat » sont compatible : un fichier existant ne porte que les sections modifiées.
  - Raison : Les stories sty-058 et sty-059 se sont arrêtées sur deux échecs de la CI avec la même empreinte contract : un fichier OpenAPI complet est pris par le script ci/contract pour un nouveau contrat et remplace la base du back end (même cause que ftr-005#d27). Règle de agf-architecture, « Contract changes of a feature », point 2 : un contrat nouveau s'écrit en entier, un contrat existant ne porte que les sections modifiées, jamais une copie du contrat entier. Comparaison des clés gardées avec le fichier d'avant : égales.
  - Décidé par : Architect
- **d15** · 2026-10-23 · Acceptation de ftr-006 pour le build, sur les tests d'acceptation agf-studio-acceptance@9791dc347be042f9b5a5ce17676c5ca6829d3988 (retour en conception pendant le build). Verdict global : bon. Seules les décisions enregistrées depuis le verdict ftr-006#d13 sont revues, le périmètre du build étant figé : ftr-006#d14 et, côté stories, sty-061#d5, sty-061#d6 et sty-061#d8. Dimensions : structure solide ; pourquoi et résultat correcte ; périmètre correcte ; contrats correcte ; terminé quand correcte ; découpage correcte ; cohérence avec ftr-010 correcte. Constats : faible, ftr-006#d14 rend artifact-graph.yaml et decision-log.yaml partiels (paths et components seulement, valeurs inchangées) : les deux lignes de « Évolutions de contrat » restent compatible et nomment sty-058 et sty-059, aucune confirmation de contrat n'est à refaire ; faible, sty-061#d5 ajoute l'identifiant de test artifact-local-graph-edge (sc-005#d1) pour asserter req-022#ac1, ce qui change les tests d'acceptation et non le comportement attendu ; faible, sty-061#d8 fusionne le graphe local avec la refonte de ftr-010 (squelette, messages d'état, grille), ce qui lève le constat de cohérence de ftr-006#d13 ; les scénarios de sty-061 encore en échec sont le travail du builder, pas un défaut de la feature ; faible, ftr-006#d1 cite adr-015, regroupée dans adr-015 (check.py), une décision ne s'édite pas ; moyenne, ftr-006#q1 reste ouverte, contournée par sty-061#c3. Aucun constat ne touche le résultat ni le périmètre de la feature.
  - Raison : Lecture de la feature, des stories sty-058 à sty-064 (six done, sty-061 in-progress), de leurs décisions depuis ftr-006#d13, des fichiers contracts/artifact-graph.yaml et contracts/decision-log.yaml et de check.py ; entries.py verdict donnait acceptée sur agf-studio-acceptance@14bc261, remplacé ici par le commit des tests acceptés.
  - Remplace : ftr-006#d13
  - Décidé par : product
  - Verdict : acceptée
  - Tests d'acceptation : agf-studio-acceptance@9791dc347be042f9b5a5ce17676c5ca6829d3988
- **d17** · 2026-11-01 · Passage au statut done confirmé : Chaque décision qui vaut pour tout le produit a été reportée dans les décisions permanentes du PRD ou dans l'architecture comme ADR, en citant cette feature.
  - Raison : confirmé par product owner d'agf-studio (clôture demandée le 2026-11-01 ; ftr-006#d5 portée par prd#d41 et prd#d44, les autres décisions sont de tranche, de contrat partiel ou de processus ; req-022 et req-026 actives ; ftr-006#q1 répondue par ftr-006#d16)
  - Décidé par : product owner d'agf-studio (clôture demandée le 2026-11-01 ; ftr-006#d5 portée par prd#d41 et prd#d44, les autres décisions sont de tranche, de contrat partiel ou de processus ; req-022 et req-026 actives ; ftr-006#q1 répondue par ftr-006#d16)
- **d18** · 2026-11-01 · ftr-006#q1 est répondue : le motif de clé d'artefact du back (ArtifactKey.PATTERN, validateur partagé de sty-076#c2) reconnaît désormais les clés d'écran (par exemple sc-005) et de capability (par exemple cap-navigation) en plus des types numérotés et des documents vivants ; choisir un tel point du graphe local (req-022#ac2) ne mène plus à une erreur 400. Preuves [observé] : ArtifactKeyValidationTest (formes valides et refus des formes dangereuses) et GetArtifactGraphServiceTest (lecture du graphe pour sc-005 et cap-navigation), back main 57b4744. Ni élargissement du contrat dans ftr-006 ni bug sur ftr-003 ne sont nécessaires.
  - Raison : Remplace ftr-006#d16 : un motif générique d'identifiant y était lu comme un lien non résolu par le contrôle.
  - Remplace : ftr-006#d16
  - Décidé par : architect

## Questions ouvertes
