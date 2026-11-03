---
id: req-028
type: requirement
title: Ouvrir l'espace déclaré dans la configuration
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-020
features:
  - ftr-005
replaces: null
adrs:
  - adr-025
---

# req-028 · Ouvrir l'espace déclaré dans la configuration

## Requirement

Quand l'utilisateur ouvre l'application, le système doit ouvrir l'espace déclaré dans la configuration du poste et montrer son aperçu.
Si le dossier déclaré est introuvable, alors le système doit dire quel espace ne s'ouvre pas, sans afficher les artefacts d'un autre espace.
Si le dossier déclaré n'est pas un vault, faute de dossier `agf-method/`, alors le système doit dire quel espace ne s'ouvre pas, sans afficher les artefacts d'un autre espace.
Si la lecture de la liste des artefacts de l'espace échoue ou dépasse 10 secondes `[hypothèse]`, alors le système doit dire quel espace ne s'ouvre pas, sans afficher les artefacts d'un autre espace.

## Critères d'acceptation

**ac1 · retiré.** « Les vaults configurés sont proposés » : Critère retiré de la tranche locale, qui n'a qu'un espace déclaré (`prd#d32`) : il revient avec le choix entre plusieurs espaces de la tranche partagée. Son numéro n'est pas réutilisé, les contrats de `ftr-003` citent les critères de ce requirement.

### ac2 · L'espace déclaré s'ouvre

```gherkin
Étant donné un espace « ABC » déclaré dans la configuration du poste, dont le dossier est un vault qui contient un artefact « Relances »
Quand l'utilisateur ouvre l'application
Alors l'aperçu de l'espace « ABC » s'affiche
Et la liste des artefacts montre « Relances »
```

### ac3 · Le dossier déclaré est introuvable

```gherkin
Étant donné un espace « ABC » déclaré dans la configuration du poste, dont le dossier est introuvable
Quand l'utilisateur ouvre l'application
Alors le système dit que l'espace « ABC » ne s'ouvre pas
Et aucun artefact d'un autre espace n'est affiché
```

### ac4 · Le dossier déclaré n'est pas un vault

```gherkin
Étant donné un espace « ABC » déclaré dans la configuration du poste, dont le dossier existe mais ne contient pas de dossier `agf-method/`
Quand l'utilisateur ouvre l'application
Alors le système dit que l'espace « ABC » ne s'ouvre pas, parce que son dossier n'est pas un vault
Et aucun artefact d'un autre espace n'est affiché
```

### ac5 · La lecture de la liste échoue ou dépasse le délai

```gherkin
Étant donné un espace « ABC » déclaré dans la configuration du poste, dont le vault est lisible mais dont la lecture de la liste des artefacts échoue, ou dépasse 10 secondes `[hypothèse]`
Quand l'utilisateur ouvre l'application
Alors le système dit que l'espace « ABC » ne s'ouvre pas, faute de pouvoir lire sa liste d'artefacts
Et aucun artefact d'un autre espace n'est affiché
Et la page n'est pas vide
```

Le délai de 10 secondes est une `[hypothèse]` que le product owner confirme ; le comportement vaut pour tout écran construit par un script d'agf-method, et les requirements `req-020` et `req-021` le répètent pour les liens d'une page.

## Hors périmètre

- Déclarer l'espace dans la configuration du poste : la configuration du profil local le porte (`adr-025`).
- Choisir entre plusieurs espaces, et se connecter : tranche partagée (`prd#d32`, voir `cap-acces`).
- Lister les artefacts de l'espace ouvert (voir `cap-consultation`).

## Décisions

- **d2** · 2026-10-21 · [déclaré] (product owner d'agf-studio, 2026-10-21) Le requirement est réécrit pour l'espace unique déclaré dans la configuration du poste : à l'ouverture de l'application, le système ouvre cet espace et montre son aperçu ; si le dossier est introuvable, n'est pas un vault (pas de dossier agf-method/) ou si la lecture de la liste des artefacts échoue ou dépasse 10 secondes [hypothèse], il dit quel espace ne s'ouvre pas et n'affiche rien d'un autre. Le titre devient « Ouvrir l'espace déclaré dans la configuration ». Les numéros de critères sont gardés, car les contrats de ftr-003, l'architecture et l'experience les citent : ac1 (vaults proposés par leur nom) est barré, retiré de la tranche locale ; ac2 est l'ouverture de l'espace déclaré ; ac3, ac4 et ac5 gardent leur sens (introuvable, pas un vault, lecture en échec ou trop lente).
  - Raison : La tranche locale n'a qu'un espace, déclaré dans la configuration du poste, sans connexion (prd#d32, adr-025, cap-administration#d6) ; le choix entre plusieurs vaults vient avec la tranche partagée. Le requirement reste proposed, sans feature : le product manager crée la feature ensuite. Le délai de 10 secondes reste une hypothèse à confirmer. Remplace req-028#d1, dont le texte annonçait cinq critères réécrits alors que les numéros sont gardés.
  - Alternatives écartées : Renuméroter les critères de 1 à 4 : écarté, cela casserait les citations req-028#ac3 à req-028#ac5 des contrats de ftr-003. Garder le choix entre plusieurs vaults : écarté, il appartient à la tranche partagée.
  - Remplace : req-028#d1
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
_1 décision remplacée, voir l'historique._

- **d3** · 2026-10-23 · Verdict global : bon (revue du code, tour 2, run code-reviewer-f866e71f) : Réussite au tour 2. Corrections des retours précédents : F1 corrigé, F2 corrigé, F3 non corrigé (minor, reporté ici en F1). Deux minors : la lecture bornée est toujours en double, et le contrat ne nomme plus le nouveau code `vault-folder-not-found`.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d4** · 2026-10-23 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d5** · 2026-11-01 · Correction de référence : le texte citait adr-025 d'avant le regroupement ; il cite adr-025, qui porte la configuration du profil local et l'espace déclaré par le trigramme. Aucun comportement, critère ni statut ne change.
  - Raison : Consolidation des ADR autorisée par architecture#d65 ; correction de référence vivante uniquement (mission 73-B).
  - Décidé par : Architect (mandat du product owner)
