---
id: req-027
type: requirement
title: Lister les repositories liés de l'espace
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-018
features:
  - ftr-005
replaces: null
adrs: []
---

# req-027 · Lister les repositories liés de l'espace

## Requirement

Quand l'utilisateur ouvre l'affichage des repositories de l'espace ouvert, le système doit lister chaque repository que le vault de l'espace déclare, avec son nom, son remote, sa branche et son rôle, le remote étant montré sans le credential qu'il peut contenir, et le rôle étant le champ `kind` de l'artefact du repository dans `product-knowledge/architecture/repositories/`.
Si aucun artefact de repository de l'architecture ne décrit un repository déclaré, alors le système doit le lister sans rôle et le dire sur sa ligne.

## Critères d'acceptation

### ac1 · Chaque repository lié est listé

```gherkin
Étant donné un vault qui déclare deux repositories, « api » (remote `git@example.org:produit/api.git`, branche main) et « web » (remote `git@example.org:produit/web.git`, branche develop)
Quand l'utilisateur ouvre l'affichage des repositories
Alors la liste contient deux lignes
Et la première montre le nom « api », le remote `git@example.org:produit/api.git` et la branche main
Et la seconde montre le nom « web », le remote `git@example.org:produit/web.git` et la branche develop
```

### ac2 · Un vault sans repository lié

```gherkin
Étant donné un vault qui ne déclare aucun repository
Quand l'utilisateur ouvre l'affichage des repositories
Alors le système dit qu'aucun repository n'est lié à ce vault
```

### ac3 · Un repository ajouté apparaît

```gherkin
Étant donné un vault dont l'affichage des repositories liste un repository
Et un second repository déclaré ensuite par le vault
Quand l'utilisateur ouvre de nouveau l'affichage des repositories
Alors la liste contient les deux repositories
```

### ac4 · Un remote qui contient un credential

```gherkin
Étant donné un vault qui déclare un repository « api » dont le remote est `https://utilisateur-a:secret-a@example.org/produit/api.git`
Quand l'utilisateur ouvre l'affichage des repositories
Alors la ligne de « api » montre le remote `https://example.org/produit/api.git`
Et ni « utilisateur-a » ni « secret-a » ne s'affiche
```

### ac5 · Chaque repository montre son rôle

```gherkin
Étant donné un vault qui déclare deux repositories, « api » et « web »
Et un artefact de repository de l'architecture pour « api » avec `kind` « back end », et un artefact pour « web » avec `kind` « front end »
Quand l'utilisateur ouvre l'affichage des repositories
Alors la ligne de « api » montre le rôle « back end »
Et la ligne de « web » montre le rôle « front end »
```

### ac6 · Un repository que l'architecture ne décrit pas

```gherkin
Étant donné un vault qui déclare deux repositories, « api » et « batch »
Et un artefact de repository de l'architecture pour « api » avec `kind` « back end », et aucun artefact pour « batch »
Quand l'utilisateur ouvre l'affichage des repositories
Alors la liste contient les deux lignes
Et la ligne de « batch » ne montre aucun rôle
Et elle dit que l'architecture ne décrit pas ce repository
```

## Hors périmètre

- Déclarer, modifier ou supprimer un repository lié : le vault le déclare, agf-studio le lit.
- Lire le contenu d'un repository lié `[hypothèse]`.
- Source du comportement : `uv run agf-method/scripts/resolve.py --config` donne les repositories que le vault déclare, sous la clé `repositories[]` avec `name`, `remote` et `branch` `[observé]`.
- Le rôle d'un repository vient du champ `kind` de son artefact dans `product-knowledge/architecture/repositories/`, que l'architecture doit décrire pour chaque repository (contrainte de `cap-administration`) `[déclaré]` (product owner d'agf-studio, 2026-10-20).
- Choisir quels repositories lier à l'espace : voir `req-044`.
- Le masquage d'un credential n'est demandé par aucune source : c'est un choix de prudence `[hypothèse]` du coordinateur.

## Décisions

- **d1** · 2026-10-21 · [déclaré] (product owner d'agf-studio, 2026-10-21) Le requirement parle de l'espace et non d'un « vault ouvert » ; les quatre critères sont gardés. Chaque repository montre aussi son rôle, tel que la section « Repositories » de l'architecture le décrit (contrainte de cap-administration) : ac5 le prouve, et ac6 couvre un repository que l'architecture ne décrit pas, listé sans rôle avec une ligne qui le dit. Le titre devient « Lister les repositories liés de l'espace ».
  - Raison : La tranche locale n'a qu'un espace (prd#d32, adr-025), et le rôle de chaque repository est la contrainte de cap-administration pour que le tech lead choisisse en connaissance de cause (cap-administration, Contraintes). Les critères ac1 à ac4 ne sont pas modifiés ; ac5 et ac6 sont ajoutés.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d2** · 2026-10-22 · [déclaré] Le rôle d'un repository se lit dans le champ `kind` de son artefact sous `product-knowledge/architecture/repositories/`, et non dans une section `## Repositories` de l'architecture ; ac5 et ac6 sont réécrits sur ce champ, et l'énoncé et le hors périmètre suivent.
  - Raison : Le finding de la revue de spec de ftr-005 : la section `## Repositories` n'existe pas dans ce vault, et chaque repository a son artefact dont le champ `kind` donne le rôle (architecture, d3). Requirement proposé, sans ticket qui le cite : réécrit sur place, id conservé.
  - Décidé par : analyst
- **d3** · 2026-10-22 · Revue de conception de ftr-005, seconde passe après la reprise, sur req-027 seulement (lentilles adversarial et edge-case-hunter ; angles développeur, UX designer, product manager, architecte) : verdict excellent. Dimensions : développeur correcte ; UX designer correcte ; product manager correcte ; architecte correcte. Constat critique de ftr-005#d14 corrigé : l'énoncé, ac5, ac6 et le hors périmètre lisent le rôle dans le champ kind de l'artefact repository de product-knowledge/architecture/repositories/ (req-027#d2). Constats. Faible : aucun critère ne dit ce que montre une ligne quand l'artefact du repository existe mais que son kind est vide ou illisible ; seul sty-036#c1 le dit (correction : étendre ac6 ou l'énoncé « Si aucun artefact … ne décrit » à un kind absent) ; la correspondance entre un repository déclaré et son artefact (identifiant de l'artefact égal au nom déclaré) reste implicite dans ac5 et ac6 (correction : le dire dans l'énoncé) ; le hors périmètre attribue au product owner du 2026-10-20 la règle du champ kind, alors que sa déclaration portait sur le rôle décrit par l'architecture, le champ kind venant de req-027#d2 (correction : citer req-027#d2 pour le champ).
  - Raison : Revue de conception de la factory avant l'Accept, passe limitée aux artefacts de la reprise (req-027, sty-036) ; aucune correction appliquée par le relecteur, les constats sont à reprendre par agf-capability.
  - Décidé par : reviewer
- **d4** · 2026-10-23 · Revue du code : passed au tour 1 (run code-reviewer-e68a8787) : Réussite : aucun retour. Le front affiche le rôle, ou la mention de sc-009#st2 avec ses data-testid, sans toucher au nom, au remote ni à la branche. Les tests back (rôles, kind absent, nul, vide ou illisible) et front couvrent req-027#ac5, req-027#ac6 et sty-036#c1, et les trois captures sont conformes à sc-009#st2.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d5** · 2026-10-23 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
