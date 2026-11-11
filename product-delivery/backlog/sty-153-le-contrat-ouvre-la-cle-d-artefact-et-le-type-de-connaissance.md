---
id: sty-153
type: story
title: "Le contrat ouvre la clé d'artefact et le type de connaissance, que le back end valide contre la méthode installée"
status: draft
template_version: 4
requirements: [req-016, req-082]
depends_on: [sty-150]
role: builder
repositories: [agf-studio-back]
---

# sty-153 · Le contrat ouvre la clé d'artefact et le type de connaissance, que le back end valide contre la méthode installée

## Description

Le contrat de l'API ne liste plus ni préfixes de clé ni types de connaissance : la clé et le type de connaissance sont des chaînes ouvertes, que le back end valide à sa frontière contre la méthode installée, et les conversations déjà enregistrées se relisent telles quelles (req-016, req-082, adr-031).

## Critères d'acceptation

- `req-016#ac1` « La page de l'artefact s'affiche »
  La page, les liens, le graphe, l'historique et le diff d'un artefact valide continuent de s'ouvrir, avec le nouveau contrat.
- `req-082#ac1` « Reprendre une question ouverte »
  La clé de la reprise garde le même verdict sous le nouveau contrat.

1. **La clé du contrat n'a que la forme lexicale** (`sty-153#c1`)
   **Étant donné** le contrat publié par le back end
   **Quand** on lit la clé des cinq routes d'artefact (détail, liens, graphe, historique, diff) et la clé de la reprise
   **Alors** chacune est une chaîne de motif `^[a-z][a-z0-9-]{0,127}$`, sans préfixe ni nom de type
   **Et** la description dit que la clé est contrôlée contre la méthode installée
2. **Les types de connaissance du contrat sont des chaînes ouvertes** (`sty-153#c2`)
   **Étant donné** le type de connaissance du contrat (la conversation locale) et le type de connaissance des trois schémas de contexte de l'API v2 des conversations
   **Quand** on lit leur définition dans le contrat de l'API et dans le fichier de contrat des conversations v2
   **Alors** chacun est une chaîne sans énumération
   **Et** les deux fichiers restent identiques pour ces trois schémas
3. **Un nouveau type de connaissance est validé contre la méthode installée** (`sty-153#c3`)
   **Étant donné** une méthode installée dont le registre a le type `outcome`
   **Quand** une conversation est ouverte, par la conversation locale ou par l'API v2, avec le type de connaissance `outcome`, puis avec `zzz`
   **Alors** `outcome` est accepté
   **Et** `zzz` est refusé avec la réponse d'entrée invalide qui existe déjà, et le refus ne dépend plus d'aucune liste de types écrite dans le back end
   **Et** quand le registre est indisponible, la réponse est l'indisponibilité qui existe déjà : le type n'est ni accepté ni refusé, sans repli permissif
4. **Une conversation déjà enregistrée se relit telle qu'enregistrée** (`sty-153#c4`)
   **Étant donné** une conversation enregistrée avec le type de connaissance `kpis`, un ancien nom pluriel qui n'est pas un type de la méthode
   **Quand** elle est relue, listée ou reprise
   **Alors** son type de connaissance est rendu tel qu'enregistré, `kpis`
   **Et** rien ne la migre, et une conversation neuve avec `kpis` est refusée comme `zzz`
5. **Le contrat ne change que ce qui est prévu** (`sty-153#c5`)
   **Étant donné** le contrat d'aujourd'hui et le nouveau
   **Quand** on les compare avec `oasdiff`
   **Alors** la comparaison liste exactement les changements prévus (la clé des cinq routes et de la reprise, le type de connaissance et ses trois propriétés de l'API v2) et aucun autre
   **Et** la génération du contrat, `ci/contract`, passe avec les fichiers de changement décrits dans les Limites
6. **Les tests de contrat gardent le motif lexical** (`sty-153#c6`)
   **Étant donné** les tests de contrat de `ci/unit`
   **Quand** le motif d'une des six clés du contrat redevient une liste de préfixes, ou qu'un type de connaissance redevient une énumération
   **Alors** un test de contrat échoue
   **Et** un test affirme à nouveau le motif lexical des six clés

## Limites

- À ne pas modifier : les clés valides d'aujourd'hui (`cap-administration`, `sc-002`, `req-082`, `architecture`, `out-001`) restent valides ; une forme valide ne prouve pas l'existence ; un artefact absent reste introuvable.
- À ne pas modifier : les lignes de progression et leur type dans le contrat (sty-154), la validation d'une clé par le registre (sty-150), la version acceptée de la méthode et le registre (sty-149).
- À ne pas modifier : les conversations enregistrées, leur état et leur contenu ; seule la lecture du type de connaissance qu'elles portent reste ce qu'elle était.
- Le front d'aujourd'hui envoie encore les anciens noms pluriels : cette story et celle du front (sty-155) se livrent ensemble, sans période où un front d'avant parle à un back end d'après.
- Non spécifié ici : les lignes de « Évolutions d'interface » des features qui possèdent les contrats, que cette story ne modifie pas.

## Références

- adr-031 — la clé est une chaîne ouverte validée contre le registre, après un contrôle lexical ; `knowledgeType` est une chaîne ouverte
- adr-004 — un changement de contrat s'écrit dans le dossier `contracts/` de la feature, avec les seules sections changées
- adr-004 — les fichiers de changement s'ajoutent dans le dossier `contracts/` de la feature qui possède chaque contrat, avec les seules sections changées : le développeur les ajoute (la clé des quatre routes de lecture d'un artefact dans ftr-003, celle du graphe dans ftr-006, celle de la reprise dans ftr-013, les contextes de l'API v2 dans ftr-015, le type de connaissance de la conversation locale dans ftr-027)
- adr-015 — validation des arguments avant tout processus
- sty-149 — le registre de la méthode par vault, lu ici pour valider le type de connaissance
- sty-150 — la clé est valide quand elle correspond au motif d'un type du registre ; le test d'égalité avec l'ancienne constante y disparaît
- sty-154 — les lignes de progression du contrat
- sty-155 — le front envoie les noms de type de la méthode
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- `agf-studio-back:contracts/openapi.yaml` — la clé des cinq routes et de la reprise, le type de connaissance et ses trois emplois dans l'API v2
- `agf-studio-back:contracts/conversations-v2.json` — le fichier source des contextes v2, identique au fragment de l'API
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/runtime/journal/Journal.java` — la forme lexicale déjà employée pour le type de connaissance enregistré
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/contract/OpenApiContractTest.java` — les assertions de motif de clé du contrat
- `agf-studio-back:ci/contract` — la comparaison du contrat généré au contrat agréé

## Décisions

- **d1** · 2026-11-12 · [déclaré] Les listes propres au contrat, dont le type de connaissance et le motif de clé, deviennent des chaînes ouvertes validées contre la méthode (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Open strings validated against the method »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; le texte est dans adr-031.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-12 · [déclaré] Dans l'API v2 des conversations, le contexte d'une conversation porte les noms de type de la méthode, et les conversations déjà enregistrées restent lisibles (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « The method's type names »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle remplace les dix noms pluriels propres à studio.
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-11-12 · [déclaré] La spécification vit dans des stories du backlog, les fichiers de changement de contrat s'ajoutant sous les features qui les possèdent (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Backlog stories, change files added under the owning features »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation).
  - Décidé par : product owner d'agf-studio
- **d4** · 2026-11-12 · [déclaré] Le contrôle du contrat, ici, veut dire deux vérifications (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « The two checks ») : les tests de contrat du repository dans `ci/unit`, et une comparaison `oasdiff` du contrat d'aujourd'hui avec le nouveau, qui montre exactement les changements prévus et rien d'autre.
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle fonde sty-153#c5 et sty-153#c6.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-11-12 · [hypothèse] Un type de connaissance déjà enregistré dans une conversation sous un ancien nom pluriel (`kpis`, `opportunities`…) est relu et montré tel qu'enregistré ; rien ne migre les conversations enregistrées. Le product owner est à confirmer.
  - Raison : Lecture la plus prudente de la décision du product owner sur les noms de type de la méthode « avec les conversations déjà enregistrées lisibles » : ce qui change le moins pour l'utilisateur.
  - Décidé par : coordination
- **d6** · 2026-11-12 · [hypothèse] Un nouveau type de connaissance qui n'est pas un type de la méthode installée est refusé à la frontière avec la réponse d'entrée invalide qui existe déjà ; quand le registre est indisponible, la réponse est l'indisponibilité qui existe déjà, sans accepter ni refuser. Le product owner est à confirmer.
  - Raison : Lecture la plus prudente : aucune réponse nouvelle, donc aucun changement de contrat de réponse ; adr-015 refuse tout repli permissif.
  - Décidé par : coordination
- **d7** · 2026-11-12 · [hypothèse] La skill des tickets n'écrit pas les fichiers de contrat, qui sont ceux d'agf-architecture et des features, et cette passe ne modifie aucune feature : la story dit quels fichiers de changement son développeur ajoute et dans quelle feature (ftr-003, ftr-006, ftr-013, ftr-015, ftr-027), et laisse au product owner les lignes de « Évolutions d'interface ». La nature de ces lignes (compatible ou cassante) est à décider avec elles : la comparaison avec la version publiée ne montre aucune rupture, celle avec le contrat d'aujourd'hui en montre. Le product owner est à confirmer.
  - Raison : adr-004 place les fichiers de changement dans le dossier des features, qui sont au product owner ; mesure d'oasdiff 1.37.0 faite par la coordination le 2026-11-11.
  - Décidé par : coordination
- **d8** · 2026-11-12 · [hypothèse] La clé du contrat porte le motif lexical `^[a-z][a-z0-9-]{0,127}$`, non l'absence de motif : c'est ce que le back end contrôle avant tout processus. Cette story et celle du front (sty-155) se livrent ensemble, parce que le front d'aujourd'hui envoie encore les anciens noms pluriels que le back end refuse ensuite. Le product owner est à confirmer.
  - Raison : Le motif lexical est le défaut de la conception de l'amélioration (le point sur la clé du contrat) ; la livraison commune est la lecture la plus prudente pour l'utilisateur.
  - Décidé par : coordination
