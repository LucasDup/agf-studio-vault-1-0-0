---
id: ftr-005
type: feature
title: Entrer dans son espace et voir ses repositories liés
status: draft
template_version: 4
kpis: []
depends_on: []
---

# ftr-005 · Entrer dans son espace et voir ses repositories liés

## Pourquoi

Le cadrage du 2026-10-20 appelle l'affichage des repositories liés un point « très important » `[déclaré]` (product owner d'agf-studio, `inbox/cadrage-agf-studio-2026-10-20.md`, transcription), et le product owner le veut dans la tranche locale maintenant `[déclaré]` (product owner d'agf-studio, 2026-10-21).
La tranche locale n'a qu'un espace, déclaré dans la configuration du poste (`prd#d32`, `adr-053`) ; aujourd'hui l'utilisateur arrive sur un écran « Choix du vault » qui liste les vaults configurés, et aucun écran ne montre un repository `[observé]` (`agf-studio-front:src/app/artifacts/vault-picker.component.ts`, `agf-studio-front:src/app/app.routes.ts`).
Les product owners et les business analysts de l'équipe d'agf-studio sont concernés : ils ne devraient ni choisir un vault ni ouvrir `agf-method/config.toml` pour savoir où est le code de leur produit (`jrn-010`).
La feature vient après `ftr-003`, dont elle prolonge la lecture du vault, et avant que `ftr-002` ait besoin de l'espace ouvert dès l'arrivée `[hypothèse]` ; elle ne dépend d'aucune des deux.
Elle sert `kpi-001` indirectement, en rendant l'espace lisible, sans le déplacer elle-même.

## Résultat attendu

Un product owner ouvre agf-studio et arrive dans son espace, avec ses repositories liés et le rôle de chacun, sans rien configurer.

## Périmètre

**Dans le périmètre**

- L'ouverture de l'application sur l'espace déclaré dans la configuration du poste, avec son aperçu ; quand cet espace ne s'ouvre pas, l'application dit lequel (`cap-administration`, `req-028`).
- L'affichage des repositories liés de l'espace : pour chaque repository que le vault déclare, son nom, son remote sans credential, sa branche et son rôle (`cap-administration`, `req-027`).

**Hors périmètre**

- Plusieurs espaces et le choix entre eux, la connexion, le choix des repositories par le tech lead (`req-044`) et les jetons GitLab : tranche partagée (`ftr-001`, `prd#d32`).
- Déclarer, modifier ou supprimer un repository lié, et écrire dans un repository : le vault déclare, agf-studio lit (`req-027`).
- Le statut de synchronisation de la documentation avec l'outil de documentation rétro (`opp-021`).

**Contraintes**

- Le vault se lit par les scripts d'agf-method, `resolve.py --config` pour les repositories qu'il déclare (`prd#d5`, `adr-018`).
- Le remote est montré sans le credential qu'il contient (`req-027#ac4`).
- Accessibilité de l'écran : `req-038`.

## Évolutions de contrat

| Contrat | Fichier | Nature |
|---|---|---|
| `repositories` | `repositories.yaml` | compatible |

`repositories` est la nouvelle route `GET …/vaults/{vault}/repositories` de la section « Contrats » de l'architecture.
`vaults` est déjà écrit pour `ftr-003` (`vaults.yaml`) ; `req-028` en réduit l'usage à l'espace déclaré sans en changer la forme, et cette feature n'en écrit donc aucun fichier.

## Terminé quand

1. À l'ouverture de l'application, l'aperçu de l'espace déclaré s'affiche avec la liste de ses artefacts, sans écran de choix de vault (`req-028#ac2`).
2. Un espace dont le dossier est introuvable, n'est pas un vault ou ne se lit pas à temps est nommé dans le message de l'application, qui n'affiche aucun artefact d'un autre espace (`req-028#ac3`, `req-028#ac4`, `req-028#ac5`).
3. L'affichage des repositories liste chaque repository que le vault déclare avec son nom, son remote et sa branche, et dit qu'aucun repository n'est lié quand le vault n'en déclare aucun (`req-027#ac1`, `req-027#ac2`).
4. Un repository que le vault déclare ensuite apparaît quand l'utilisateur ouvre de nouveau l'affichage (`req-027#ac3`).
5. Un remote qui contient un identifiant et un mot de passe s'affiche sans eux (`req-027#ac4`).
6. Chaque repository montre le rôle que la section « Repositories » de l'architecture lui donne, et un repository que l'architecture ne décrit pas est listé sans rôle, avec une mention qui le dit (`req-027#ac5`, `req-027#ac6`).

## Hypothèses

- Le délai de 10 secondes de la lecture de la liste des artefacts est celui de `req-028`, que le product owner doit encore confirmer `[hypothèse]`.

## Décisions

- **d1** · 2026-10-21 · La feature groupe req-028 (ouvrir l'espace déclaré dans la configuration) et req-027 (lister les repositories liés avec leur rôle) pour la tranche locale ; l'affichage des repositories liés quitte ftr-001 pour elle, et le choix des repositories par le tech lead (req-044) reste dans ftr-001. [déclaré] (product owner d'agf-studio, 2026-10-21)
  - Raison : Le cadrage du 2026-10-20 appelle l'affichage des repositories liés « très important », et le product owner le veut dans la tranche locale maintenant, où l'espace est déclaré dans la configuration du poste (prd#d32, adr-053). La feature ne dépend ni de ftr-003 ni de ftr-002 ; elle ne déplace aucun KPI directement (kpis vide) et sert kpi-001 en rendant l'espace lisible.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d2** · 2026-10-21 · Revue cas limites (lentille edge-case-hunter) de la feature et de req-027 et req-028 : verdict passable. Dimensions : valeur et résultat attendu correcte ; périmètre et hors périmètre solide ; terminé quand correcte (six contrôles, chacun cite son critère) ; contrats correcte (une route nouvelle, compatible) ; décisions et questions correcte. Constats. Élevée : la section Contrats et les conventions de l'architecture citent req-028#ac4 pour la lecture en échec ou trop lente, qui est req-028#ac5 (les critères gardent leurs numéros, le premier est retiré) ; le fichier repositories.yaml citait ac2, ac3 et ac4 pour l'introuvable, le pas un vault et la lecture en échec, il est corrigé en ac3, ac4 et ac5 comme les contrats de ftr-003 (ftr-005#q8). Moyenne : aucun critère ne dit ce qui s'ouvre quand la configuration du poste ne déclare aucun espace ou en déclare plusieurs (ftr-005#q5) ; l'architecture sans section Repositories ou illisible n'est pas traitée, seul un repository non décrit l'est (req-027#ac6, ftr-005#q6) ; req-027#ac4 ne couvre que l'identifiant et le mot de passe d'un remote https, pas un jeton seul ni un remote qui n'est pas une URL (ftr-005#q7). Faible : jrn-010 (étapes s1 et s2) décrit encore le choix entre plusieurs vaults, critère que req-028 a retiré ; la feature ne cible aucun KPI, ce qui est permis. Aucun constat critique, aucune question bloquante.
  - Raison : Gate de la feature : la lentille edge-case-hunter doit avoir tourné avant validated. Revue faite par exécution headless, sans correction du fond des requirements : les constats moyens sont des questions ouvertes non bloquantes ; le constat élevé relève de l'architecte (section Contrats) et de l'UX designer (jrn-010) pour la correction des artefacts qu'ils possèdent.
  - Décidé par : exécution headless

## Questions ouvertes

- **q5** · 2026-10-21 · open · Que fait l'application quand la configuration du poste ne déclare aucun espace, ou en déclare plusieurs ? req-028 ne décrit que « l'espace déclaré » et retire le choix entre plusieurs espaces (ac1) ; aucun critère ne dit quel espace s'ouvre, ni ce qui s'affiche quand il n'y en a aucun.
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
- **q6** · 2026-10-21 · open · Que montre l'affichage des repositories quand l'architecture du vault n'a pas de section « Repositories », ou n'est pas lisible ? req-027#ac6 ne couvre qu'un repository que la section ne mentionne pas ; faut-il lister tous les repositories sans rôle, ou dire que la lecture des rôles échoue ?
  - Posée par : exécution headless
  - Responsable : architect
  - Bloquante : non
- **q7** · 2026-10-21 · open · Quelles parties d'un remote faut-il retirer ? req-027#ac4 ne couvre que l'identifiant et le mot de passe d'une URL https ; un jeton seul placé avant l'hôte, un jeton en paramètre d'adresse, et un remote qui ne se lit pas comme une URL (chemin local) ne sont pas décrits, et le contrat repositories laisse la forme d'un remote illisible « à préciser ».
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
- **q8** · 2026-10-21 · open · Les citations de req-028 dans la section « Contrats » et les conventions de l'architecture sont-elles à corriger ? Les critères de req-028 gardent leurs numéros (ac1 retiré, ac3 introuvable, ac4 pas un vault, ac5 lecture en échec ou trop lente), et les contrats de ftr-003 citent ac3, ac4 et ac5 ; la section Contrats de l'architecture cite req-028#ac4 pour la lecture en échec ou trop lente, qui est ac5. Le fichier repositories.yaml de cette feature a été aligné sur ac3, ac4 et ac5.
  - Posée par : exécution headless
  - Responsable : architect
  - Bloquante : non
