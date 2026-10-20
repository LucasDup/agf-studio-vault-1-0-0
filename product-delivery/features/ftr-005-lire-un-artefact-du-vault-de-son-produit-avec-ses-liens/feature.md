---
id: ftr-005
type: feature
title: Lire un artefact du vault de son produit, avec ses liens et son historique
status: validated
template_version: 4
kpis: []
depends_on: []
---

# ftr-005 · Lire un artefact du vault de son produit, avec ses liens et son historique

## Pourquoi

agf-studio n'a encore aucun écran qui lise un vault agf-method : le code hérité ne lit que les fichiers de BMAD `[observé]` (`prd#d2`).
Les product owners et les business analysts se connectent d'abord pour « voir la connaissance du produit, ce qui est en cours, ce qui est prévu » `[déclaré]` (cadrage d'agf-studio, 2026-10-20, `inbox/cadrage-agf-studio-2026-10-20.md`), la discussion avec le super agent venant après la lecture (`prd#d7`).
Cette feature est la tranche la plus mince qui traverse toute la chaîne, du vault configuré jusqu'à la page d'un artefact : elle prouve en une fois le front, le back end, les scripts d'agf-method et la lecture de git, avant les graphes, le diff et le journal des décisions `[hypothèse]`.

## Résultat attendu

Un product owner ouvre dans agf-studio le vault de son produit et lit un artefact avec sa pastille de statut, son corps, son fichier source, ses liens dans les deux sens et la liste de ceux qui l'ont modifié et quand, sans éditeur markdown ni terminal.
Aucun KPI n'existe dans le vault : la feature n'en lie aucun, et le résultat se décide par la démonstration des « Terminé quand » ci-dessous (`prd#q8`).

## Périmètre

La feature suit la frontière de la consultation d'un seul artefact : ouvrir un vault, le parcourir en liste, lire une page, la relier à ses voisins et à ses modifications.

**Dans le périmètre**

- Choisir l'un des vaults configurés, et savoir lequel ne s'ouvre pas.
- Parcourir la liste des artefacts du vault ouvert, documents vivants compris, avec le type, le titre, le statut et le chemin du fichier source de chacun.
- Ouvrir la page d'un artefact, lire son statut en pastille, son type en tag et son corps mis en forme, sans YAML ni symboles du markdown.
- Voir sur cette page les artefacts qu'il cite et ceux qui le citent, chacun avec son ID, son titre et son statut, un ID absent du vault étant marqué introuvable.
- Voir la liste des modifications de l'artefact, de la plus récente à la plus ancienne, avec leur date et leur auteur.

**Hors périmètre**

- L'aperçu du vault avec ses comptes par type et par statut (`req-030`) : la liste suffit à une première lecture.
- Le graphe local et le graphe global (`req-022`, `req-023`) : les liens se lisent ici en listes.
- Le diff en ligne entre deux versions (`req-025`) : l'historique se limite à la liste des modifications.
- Le journal des décisions (`req-026`, `adr-034`) et l'affichage des repositories liés (`req-027`).
- La discussion avec le super agent (`req-029`) : hors de la première feature (`prd#d7`).
- La connexion de l'utilisateur et la configuration des vaults depuis l'application : les vaults se configurent hors du produit (`cap-administration#q4`, `cap-acces#q4`).
- L'action « actualiser » : aucun requirement ne la demande ; le vault est relu à chaque ouverture d'une page et sur « actualiser », qui ne fait que forcer le recalcul (`adr-027`, `adr-023`, `architecture#q22`).
- Éditer un artefact : agf-studio est une vue en lecture.

**Contraintes**

- Le produit ne garde aucune base de données : le vault, lu sur le disque dans un dossier local, est la seule source, et chaque ouverture de page revérifie le cache, donc une page n'est jamais plus ancienne que les fichiers (`adr-027`).
- Le vault se lit par les scripts d'agf-method appelés comme processus, Python et `uv` étant présents sur l'hôte du back end (`adr-018`).
- Trois lectures sont provisoires, faute de script, et nommées comme telles dans le code : la liste de tous les artefacts, les liens sortants et l'historique git (`adr-018`).
- L'historique et l'auteur viennent de git, lu par JGit sur le dossier local ; l'auteur est montré tel que git l'enregistre tant que `architecture#q15` n'est pas répondue (`adr-019`).
- Les clés `{vault}` et `{key}` d'une route sont validées avant tout processus, chaque appel de script a une limite de temps et un nombre de processus borné, et le back end n'écoute que `127.0.0.1` (`adr-033`) ; aucun requirement ne le décrit, voir `ftr-005#q6`.
- Le socle garde Java 21, Spring Boot 3.5.3 et Angular 20.3 par une exception à revoir avant le 2026-11-15 (`adr-032`).
- L'interface suit le design system « Agentic Factory » à titre d'exception au design system de l'entreprise (`prd#d6`, `ck:6-developpement-frontend-angular@7599d1c` `[document]`), sans ombre ni couleur inventée hors du design (`adr-025`).
- Le premier usage est local, sans authentification (`adr-024`, `adr-033`).

## Évolutions de contrat

Un fichier OpenAPI par contrat, dans le dossier `contracts/` de la feature, source du fichier `bmad-ihm:contracts/openapi.yaml` que la première story crée `[hypothèse]` (`adr-036`, `ftr-005#d4`).

| Contrat | Fichier | Nature |
|---|---|---|
| `vaults` | `vaults.yaml` | compatible |
| `artifact-list` | `artifact-list.yaml` | compatible |
| `artifact` | `artifact.yaml` | compatible |
| `artifact-links` | `artifact-links.yaml` | compatible |
| `artifact-history` | `artifact-history.yaml` | compatible |

## Terminé quand

1. Quand on ouvre l'application, les vaults configurés sont proposés par leur nom ; choisir le vault du produit montre la liste de ses artefacts classés par type puis par titre, chaque ligne avec son type, son titre, son statut et son chemin source, le PRD sans ID compris ; un vault introuvable ou qui n'est pas un vault est nommé sans montrer les artefacts d'un autre ; une liste que la lecture ne produit pas dans le délai est dite indisponible, sans page vide. `req-028#ac1`, `req-028#ac2`, `req-028#ac3`, `req-028#ac4`, `req-028#ac5`, `req-015#ac1`, `req-015#ac2`, `req-015#ac4`, `req-019#ac1`
2. Choisir une ligne ouvre la page de l'artefact avec son titre, son type et son chemin source ; un document vivant s'ouvre par son type ; un artefact retiré du vault depuis l'affichage de la liste donne le message « aucun artefact ne correspond », sans page vide. `req-016#ac1`, `req-016#ac2`, `req-016#ac3`, `req-019#ac2`
3. Le haut de la page montre le statut en pastille et le type en tag, sans ligne `clé: valeur` ni `---` ; deux statuts différents ont deux couleurs, un même statut la même couleur pour deux types, un statut sans couleur définie une pastille neutre qui écrit son mot ; un frontmatter illisible est dit tel et le corps s'affiche quand même. `req-017#ac1`, `req-017#ac3`, `req-017#ac4`, `req-017#ac5`, `req-017#ac6`
4. Le corps s'affiche mis en forme : intertitres, listes, gras, tableaux et blocs de code, sans les symboles du markdown ; une balise de script du corps ne s'exécute pas et n'est pas rendue comme un contenu actif. `req-018#ac1`, `req-018#ac2`, `req-018#ac3`, `req-018#ac4`
5. La page liste les artefacts qu'elle cite et ceux qui la citent, chacun avec son ID, son titre et son statut ; un ID absent du vault est marqué introuvable, et l'absence de lien est dite ; quand leur lecture échoue ou dépasse le délai, la page garde son corps et dit que les liens sont indisponibles, sans dire qu'il n'y en a aucun. `req-020#ac1`, `req-020#ac3`, `req-020#ac4`, `req-021#ac1`, `req-021#ac3`, `req-021#ac4`
6. L'historique de l'artefact liste ses modifications de la plus récente à la plus ancienne avec la date et l'auteur, sans celles d'un autre fichier ; un artefact jamais enregistré dans git, ou un vault qui n'est pas un repository git, le disent et laissent l'artefact lisible. `req-024#ac1`, `req-024#ac2`, `req-024#ac3`, `req-024#ac4`

## Hypothèses

- Les vaults sont déjà sur la machine du back end, en dossier local : le produit ne clone rien dans cette feature, le clone persistant étant reporté `[hypothèse]` (`adr-027`, `architecture` « Reporté »).
- Le premier vault ouvert est celui d'agf-studio lui-même `[hypothèse]` (`prd#q9`).
- Le suivi d'un fichier renommé (`req-024#ac5`) suppose que JGit suit les renommages, ce qui n'est pas vérifié pour la version du code `[hypothèse]` (`adr-019`) ; le critère reste à la charge des stories mais aucun « Terminé quand » ne le prouve.

## Questions ouvertes

- **q1** · 2026-10-20 · open · Un lien de la liste des liens sortants ou entrants ouvre-t-il la page de l'artefact visé d'un geste ? req-020 et req-021 listent l'ID, le titre et le statut sans dire que la ligne s'ouvre, et la lecture d'un artefact relié est le moment clé de jrn-007 (experience#q26, jrn-007#q1) [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q5** · 2026-10-20 · open · Que montre l'historique d'un artefact dont le fichier a des changements non enregistrés, ou d'un vault cloné en profondeur limitée ? req-024#ac3 ne traite que l'artefact jamais enregistré : un historique tronqué ou en retard sur le dossier se lirait comme complet [hypothèse].
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q6** · 2026-10-20 · open · Quel requirement décrit le refus d'une clé qui n'est pas un ID et l'écoute du seul poste local ? adr-033 valide {vault} et {key} avant tout processus et lie le back end à 127.0.0.1, mais aucun critère des requirements groupés ne le rend observable (une requête sur une clé qui n'est pas un ID est refusée avec un message ; l'application ne répond que sur l'adresse locale) : un requirement manque, et aucun « Terminé quand » ne le prouve [hypothèse].
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
  - À revoir le : 2026-11-15

## Décisions

- **d1** · 2026-10-20 · Revue cas limites (agf-review, lentille edge-case-hunter) de ftr-005 et de req-015, req-016, req-017, req-018, req-019, req-020, req-021, req-024 et req-028 : verdict correcte, 12 constats dont 2 élevés (corps markdown non assaini, échec d'un script pendant la lecture d'une page) reportés en ftr-005#q3 et ftr-005#q4 ; l'historique tronqué ou en retard est reporté en ftr-005#q5.
  - Raison : Constats sans criterion qui les traite : aucun vault configuré (req-028) ; ligne de liste d'un artefact au frontmatter illisible (req-015, req-017#ac6) ; deux artefacts de même titre, la ligne se choisit par titre (req-016#ac2) ; ordre des types au-delà de feature avant requirement (req-015#ac1) ; citations id#dN du corps absentes des liens entrants (req-021) ; historique très long ou commit de fusion (req-024) ; page composée de deux états du vault quand le HEAD change entre deux appels ; vault de plusieurs milliers d'artefacts sans seuil (cap-nfr) ; auteur sans nom (req-024#ac1). Aucune correction appliquée par cette exécution ; l'architecte n'a pas relu la feature, ce que la gate demande puisqu'elle touche l'architecture.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Le corps markdown assaini est un critère de req-018 (ac4), et l'échec ou le dépassement de délai d'un script d'agf-method pendant la construction d'une page est un critère de req-028 (ac5), de req-020 (ac4) et de req-021 (ac4), le délai de 10 secondes restant une [hypothèse].
  - Raison : Revue cas limites de ftr-005#d1 : deux constats élevés qui sont des manques de requirement, pas des questions de feature ; la coordination a décidé de les fermer dans les requirements avant le découpage. Le comportement n'est pas porté par req-028 seul : la liste, les liens sortants et les liens entrants se construisent par des lectures différentes, chacune avec son critère. Alternatives écartées : un critère unique sur req-028 (les deux listes de liens de la page n'auraient aucun critère à citer par leur story).
  - Alternatives écartées : Un seul critère sur req-028 pour tout écran construit par un script.
  - Décidé par : exécution headless
- **d3** · 2026-10-20 · Validation de ftr-005 contre l'architecture mise à jour : verdict global passable, la feature ne se conforme pas encore ; dimensions Décisions citées correcte, Contrats cassée, Exposition et limites mince, Pile et exception correcte ; 2 constats élevés, 3 moyens, 2 faibles.
  - Raison : Élevée : (1) la feature cite adr-014 et adr-023, remplacées pour la fraîcheur par adr-027 ; son hypothèse « dossier local ou clone complet » contredit adr-027 (clone persistant reporté) et son hors périmètre « le cache se renouvelle autrement (adr-023) » est faux (chaque ouverture revérifie la clé) ; (2) adr-026 veut un fichier OpenAPI écrit avant les controllers, la feature crée au moins vaults, artifact-list, artifact, artifact-links et artifact-history et dit « Aucune » dans Évolutions de contrat. Moyenne : (3) adr-033 valide {vault} et {key} avant tout processus et borne les appels, aucun « Terminé quand » ni requirement ne le prouve ; (4) la contrainte « local ou d'une seule équipe » (adr-024) contredit adr-033, qui n'écoute que 127.0.0.1 ; (5) l'exception adr-032 (Java 21, Spring Boot 3.5.3, Angular 20.3, revue au 2026-11-15) n'est pas citée dans les contraintes. Faible : (6) adr-018 demande que chaque lecture provisoire (liste de tous les artefacts, liens sortants, historique) soit nommée et son gap déposé, la feature n'en dit rien ; (7) le suivi des renommages de req-024#ac5 reste non vérifié (JGit, pile technique). Conformes : adr-018, adr-019, adr-024 (sans authentification), adr-025, adr-031 (seuls les champs de lien), adr-035 (statuts de resolve.py, pastille neutre). Corrections à faire par agf-feature : réécrire les contraintes et l'hypothèse, répondre à ftr-005#q2 par adr-026 avec les lignes de contrat, ajouter la validation des clés au découpage. Aucune correction appliquée par cette exécution et le statut ne change pas.
  - Décidé par : exécution headless
- **d4** · 2026-10-20 · Le contrat des routes que ftr-005 crée (vaults, artifact-list, artifact, artifact-links, artifact-history) est le fichier OpenAPI de adr-026, bmad-ihm:contracts/openapi.yaml, écrit avant les controllers ; la feature ne décrit pas ses routes dans un dossier contracts/.
  - Raison : adr-026 fixe le fichier OpenAPI comme seul endroit où la forme d'une route se lit ; il n'existe pas encore, son chemin est une [hypothèse]. Les lignes du tableau le nomment, ce que l'outil de contrôle lit comme un fichier absent du dossier contracts/ de la feature (voir le rapport).
  - Décidé par : exécution headless
- **d5** · 2026-10-20 · Passage au statut validated confirmé : 3 à 6 contrôles « terminé quand » sont écrits, chacun observable sans ouvrir une story. ; Le périmètre a au moins une entrée sous « hors périmètre ». ; La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions ; l'architecte l'a aussi relue si elle touche l'architecture. ; Aucune question ouverte ne bloque le découpage en stories.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d6** · 2026-10-20 · Découpage de ftr-005 en 8 stories, dans l'ordre sty-007 à sty-014. Contrat d'abord : sty-007 recopie les cinq fichiers de contrat de la feature dans le fichier OpenAPI du repository (adr-036). Tracer bullet : sty-009, un vault configuré s'ouvre et la page d'un artefact, ouverte par son adresse, montre sa pastille, son type, son corps et son fichier source ; sty-008 (devops) la précède pour que le back end démarre sans base ni annuaire. Après sty-009, sty-010 (liste), sty-012 (liens) et sty-014 (historique) peuvent se faire en parallèle ; sty-011 (vault qui ne s'ouvre pas, liste indisponible, artefact retiré) suit sty-010 ; sty-013 (rendu complet) suit sty-012, car req-017#ac2 se lit dans la liste des liens. Différé : le cache en mémoire d'adr-027 (aucun critère ne l'exige et la fraîcheur tient sans cache), l'action « actualiser » (architecture#q22), le retrait complet du code de la chaîne de preuve au-delà de ce qui empêche le démarrage, et les points « à préciser » des contrats. [hypothèse]
  - Raison : Les cinq lignes d'Évolutions de contrat tiennent en une seule story au lieu de cinq, parce qu'elles aboutissent dans un seul fichier et que la consigne limite le découpage à 8 tickets. Les 37 critères des neuf requirements sont cités par une story, sans copie. sty-008 est un prérequis réel du tracer bullet : le back end hérité ne démarre pas sans variables d'annuaire (rapport d'analyse 03, partie A4), donc le premier ticket n'est pas le tracer bullet ; la règle du contrat d'abord (agf-breakdown, étape 4) fait de même pour sty-007. Alternative écartée : mettre le démarrage local dans le tracer bullet, qui n'aurait plus été la tranche la plus mince.
  - Décidé par : exécution headless
- **d7** · 2026-10-20 · Vérification du découpage de ftr-005 (agf-breakdown, validate.md, exécution headless : aucun sous-agent, les règles ont été passées par la même session) : verdict passable avec réserves, aucun constat critique ni élevé. Couverture correcte (37 critères cités, le contrôle de couverture ne laisse aucun écart) ; tranches correctes ; prérequis corrects (aucun cycle) ; vérification correcte ; périmètre correct. Constats moyens : (1) la règle « le premier ticket est le tracer bullet » est rompue par sty-007 (règle du contrat d'abord) et par sty-008 (démarrage local), tous deux prérequis réels de sty-009 ; (2) sty-008 peut dépasser une session, la part du code hérité à retirer n'étant pas mesurée (sty-008#q1). Constats faibles : (3) sty-012 et sty-014 ajoutent chacun un élément à la page d'un artefact sans se dépendre ; (4) trois constats de ftr-005#d1 restent des questions ouvertes des stories (sty-009#q2, sty-014#q3, sty-010#q1), sans critère.
  - Raison : Constats relevés en passant les huit règles de tree-rules.md sur les huit stories, puis le contrôle de couverture de transition.py set ftr-005 ready --check-only, dont seul feature-not-accepted reste, attendu. Les constats moyens et faibles sont des suggestions : le découpage les accepte, parce que sty-007 et sty-008 ne peuvent pas être repliés dans sty-009 sans l'épaissir.
  - Décidé par : exécution headless
