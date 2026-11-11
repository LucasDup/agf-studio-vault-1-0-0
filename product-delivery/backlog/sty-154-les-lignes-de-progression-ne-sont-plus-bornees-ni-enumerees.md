---
id: sty-154
type: story
title: "Les lignes de progression ne sont plus bornées ni énumérées par le contrat, et outcome y remplace kpi"
status: draft
template_version: 4
requirements: [req-047]
depends_on: [sty-153]
role: builder
repositories: [agf-studio-back]
---

# sty-154 · Les lignes de progression ne sont plus bornées ni énumérées par le contrat, et outcome y remplace kpi

## Description

Le contrat ne borne plus à dix ni n'énumère les lignes de la progression, le back end y met `outcome` à la place de `kpi` et lit les documents vivants dans la règle d'identifiant de la méthode ; la liste des lignes et la définition de « fait » restent à studio, marquées provisoires (req-047, adr-031).

## Critères d'acceptation

- `req-047#ac1` « Un compte par type »
  La progression garde dix lignes dans le même ordre, avec `outcome` à la place de `kpi` ; les comptes des neuf autres lignes ne changent pas.
- `req-047#ac2` « Documentation complète »
  « Documentation complète » reste affichée quand chaque document vivant est complet et chaque type compté a tous ses artefacts faits.

1. **Le contrat ne borne ni n'énumère les lignes** (`sty-154#c1`)
   **Étant donné** le contrat de la progression d'un espace
   **Quand** on lit la liste des lignes et le type d'une ligne
   **Alors** la liste n'a ni minimum ni maximum, et sa description ne liste aucun type
   **Et** le type d'une ligne est une chaîne sans énumération, et une réponse à onze lignes dont l'une porte un type inconnu du contrat est valide
   **Et** la comparaison `oasdiff` du contrat tel que sty-153 le laisse avec le nouveau ne liste que ces changements (les bornes, la description, le type d'une ligne) et aucun autre
2. **La liste des lignes a `outcome` où `kpi` était** (`sty-154#c2`)
   **Étant donné** un vault migré en 0.14.0 qui a des artefacts de type `outcome`
   **Quand** la progression de l'espace est lue
   **Alors** les lignes sont, dans cet ordre, prd, outcome, product-glossary, capability, requirement, journey, design, experience, architecture, opportunity
   **Et** aucune ligne ne s'appelle `kpi`, et la ligne `outcome` compte les faits sur le total des artefacts `outcome` qui ne sont ni retired ni dropped
3. **Les documents vivants sont ceux que la règle d'identifiant de la méthode désigne** (`sty-154#c3`)
   **Étant donné** un registre où le type `design` a l'`id_rule` `living` et le type `capability` ne l'a pas
   **Quand** la progression est lue
   **Alors** la ligne `design` se compte comme un document vivant, « complet » ou « à faire », et la ligne `capability` comme un type compté
   **Et** aucune liste de documents vivants n'est écrite dans le back end
4. **La liste et la définition de « fait » restent à studio, marquées provisoires** (`sty-154#c4`)
   **Étant donné** le code de la progression et le document d'architecture
   **Quand** on cherche où sont la liste des lignes, leur ordre et ce qui rend un artefact « fait »
   **Alors** chacun est marqué provisoire et renvoie à l'écart déposé auprès d'agf-method le 2026-11-11
   **Et** aucun de ces éléments n'est présenté comme une valeur de la méthode

## Limites

- À ne pas modifier : ce qui rend un artefact fait (les statuts de fin, la règle des opportunités promues, l'exclusion des artefacts retired et dropped), le délai de lecture, la fraîcheur après une fusion distante, la progression indisponible qui ne marque aucun type à faire.
- À ne pas modifier : le type de connaissance des conversations et la clé d'artefact du contrat (sty-153), et ce que le front affiche (sty-155).
- Non spécifié ici : le texte de req-047, qui nomme encore « KPI » et « dix types » ; le product owner décide s'il est remplacé.
- Les fichiers de changement du contrat de la progression sont ajoutés par le développeur dans le dossier `contracts/` de ftr-027 ; la ligne de « Évolutions d'interface » reste à écrire par le product owner.

## Références

- adr-031 — le type d'une ligne est une chaîne ouverte ; les valeurs que la méthode ne sort pas encore restent provisoires
- adr-004 — le fichier de changement ne contient que les sections changées
- adr-015 — une lacune de la méthode est un feedback pour agf-method
- sty-153 — le contrat ouvert : la clé, le type de connaissance, les fichiers de changement
- sty-149 — le registre de la méthode, dont `id_rule`
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/progress/SpaceProgress.java` — la liste des dix lignes avec `kpi`
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/AgfMethodProgressReader.java` — la définition de « fait » et la liste des documents vivants
- `agf-studio-back:contracts/openapi.yaml` — les bornes de la liste, sa description et l'énumération du type d'une ligne

## Décisions

- **d1** · 2026-11-12 · [déclaré] Les valeurs que la méthode ne sort pas encore restent marquées provisoires, chacune liée à un écart déposé, sans code de la méthode dans ce travail (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Keep them marked provisional »). Ici : la liste des lignes de progression, leur ordre et ce qui rend un artefact fait, liés à l'écart déposé auprès d'agf-method le 2026-11-11 (umbrella `delivery/inbox/feedback.md`, commit `07514cb`).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle fonde sty-154#c4.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-12 · [déclaré] Les listes propres au contrat, dont le type de connaissance et le motif de clé, deviennent des chaînes ouvertes validées contre la méthode (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Open strings validated against the method »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle fonde sty-154#c1.
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-11-12 · [déclaré] La spécification vit dans des stories du backlog, les fichiers de changement de contrat s'ajoutant sous les features qui les possèdent (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Backlog stories, change files added under the owning features »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation).
  - Décidé par : product owner d'agf-studio
- **d4** · 2026-11-12 · [déclaré] Le contrôle du contrat, ici, veut dire deux vérifications (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « The two checks ») : les tests de contrat du repository dans `ci/unit`, et une comparaison `oasdiff` du contrat d'aujourd'hui avec le nouveau, qui montre exactement les changements prévus et rien d'autre.
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; sty-154 lève les bornes de la liste de progression et le type d'une ligne, que la comparaison de sty-153 montre avec les autres changements du contrat.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-11-12 · [hypothèse] Pour cette story, les deux vérifications du contrat de sty-154#d4 se lisent ainsi : les tests de contrat dans `ci/unit` suivent les changements de la progression, et la comparaison `oasdiff` se fait entre le contrat tel que sty-153 le laisse et le nouveau, et ne liste que les changements de la progression (sty-154#c1). La raison de sty-154#d4 est à lire de même. Le product owner est à confirmer.
  - Raison : La comparaison avec le contrat d'aujourd'hui, une fois sty-153 faite, contiendrait aussi les changements de sty-153 ; la lecture la plus prudente borne chaque story à ses propres changements.
  - Décidé par : coordination
- **d6** · 2026-11-12 · [hypothèse] Appliqué ici : le type d'une ligne de progression est une chaîne ouverte, et la liste des lignes n'a plus de minimum ni de maximum, comme le type de connaissance de sty-153. La borne de la liste est une conséquence de l'énumération retirée, que le product owner n'a pas nommée ; il est à confirmer.
  - Raison : Une liste bornée à dix avec un type ouvert se contredirait : la borne n'a de sens que pour l'énumération retirée.
  - Décidé par : coordination
- **d7** · 2026-11-12 · [hypothèse] req-047 n'est pas remplacé par cette passe : la story cite req-047#ac1 et req-047#ac2 comme des critères dont elle change la façon d'être tenus (`outcome` à la place de « KPI », plus de borne à dix dans le contrat), et laisse au product owner la décision de remplacer le requirement par un nouveau, qui `replaces` l'ancien. Le product owner est à confirmer.
  - Raison : Les règles de la passe interdisent de changer un requirement ; la story s'écrit sans le remplacer, le comportement visible restant les dix lignes dans le même ordre.
  - Décidé par : coordination
