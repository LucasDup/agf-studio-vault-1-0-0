---
id: cap-super-agent
type: capability
title: Discussion avec les agents
status: active
template_version: 3
---

# cap-super-agent · Discussion avec les agents

## Finalité

**Intention :** Un product owner ou un business analyst discute avec le super agent dans son espace et, s'il le veut, à côté de l'artefact qu'il lit ; le super agent prend la voix des autres agents de la méthode selon la demande, lit et écrit les artefacts de l'espace pour lui, sans VS Code ni terminal (`prd#d34`).

**Réussite :** Une conversation qui fait écrire un artefact aboutit à ce changement dans la branche principale du vault, avec l'identité de l'utilisateur dans le commit ; un conflit que l'agent ne sait pas résoudre est dit à l'utilisateur dans la conversation et rien n'est fusionné.

## Utilisateurs servis

- **Product owner** et **business analyst** : font évoluer leur produit et lui posent des questions en discutant avec les agents `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; cadrage d'agf-studio, décision 7).

## Frontière

**Inclut :**

- Les conversations avec le super agent, seul agent visible, qui exécute les skills de la méthode selon la configuration d'agf-method de l'espace (voir `cap-administration`) ; tranche locale (`prd#d32`).
- L'écriture des artefacts par les agents, sur une branche propre à chaque conversation, fusionnée par le bot à la fin de la conversation, conflits résolus par l'agent ou signalés (`prd#d30`).
- La discussion affichée à côté de l'artefact lu.
- Inviter un autre membre de l'espace dans une conversation, par exemple le tech lead pour l'architecture `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `jrn-014`) ; tranche partagée (`prd#d32`).
- La relecture des changements proposés par l'agent, affichés très simplement, validés d'un clic sur « OK », qui déclenche la fusion ; une conversation abandonnée sans « OK » garde sa branche un temps pour y revenir `[déclaré]` (product owner d'agf-studio, 2026-10-20).

**N'inclut pas :**

- Construire un harnais d'agents : agf-studio en réutilise un existant et n'en abstrait que le terminal (`prd#d13`, `architecture#q24`).
- Un sélecteur d'agent ou un passage de main entre agents : le super agent porte la voix des autres (`prd#d34`).
- Éditer le markdown à la main : ce sont les agents qui écrivent.
- L'analyse des conversations (voir `cap-mesure-usage`).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`inbox/cadrage-agf-studio-2026-10-20.md`, transcription : « Idéalement, pouvoir discuter avec le super agent sur le côté, pour interagir directement avec ces artefacts » ; décision 7) `[déclaré]`

## Questions ouvertes

## Décisions

- **d1** · 2026-10-20 · Passage au statut active confirmé : la capability passe de `draft` à `active` une fois que l'analyste a approuvé le squelette de capability ; `agf-onboarding` crée la capability directement `active`, après l'approbation de toute la liste par l'analyste (D71). ; L'identifiant est `cap-<nom-descriptif>` (ASCII en minuscules, mot français), unique et identique au nom du dossier ; `cap-nfr` est réservé aux non-functional requirements du produit entier. ; Le squelette de capability énonce une intention et au moins une ligne d'inclusion ou d'exclusion ; le signal de succès et les utilisateurs servis sont facultatifs.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-10-20 · La capability devient « Discussion avec les agents » : tous les agents de la méthode, le super agent en tête, lisent et écrivent les artefacts de l'espace pour l'utilisateur, sur une branche par conversation fusionnée par le bot ; l'identifiant cap-super-agent est gardé pour ne pas déplacer req-029.
  - Raison : Réorientation d'agf-studio en plateforme (prd#d12, prd#d13, prd#d30) [déclaré] ; carte des capabilities approuvée par le product owner d'agf-studio le 2026-10-20. Répond à la question sur l'écriture par les agents : oui, ils écrivent les artefacts. Cette entrée remplace d2, dont les alternatives citaient un identifiant de capability qui n'existe pas.
  - Alternatives écartées : Créer une nouvelle capability au nom de la discussion et retirer celle-ci : écarté, cela obligeait à déplacer req-029 pour un simple nom.
  - Remplace : cap-super-agent#d2
  - Décidé par : product owner d'agf-studio
_1 décision remplacée, voir l'historique._

- **d4** · 2026-10-20 · L'utilisateur relit les changements que l'agent propose, affichés très simplement, et les valide d'un clic sur « OK », qui déclenche la fusion de la branche de la conversation ; une conversation abandonnée sans « OK » n'est pas fusionnée et garde sa branche un temps pour y revenir.
  - Raison : Réponses du product owner d'agf-studio [déclaré] (2026-10-20) : afficher très simplement les changements pour relecture, valider par un clic, garder une durée de rétention pour une conversation abandonnée. Précise le moment de la fusion de prd#d30. Durée de rétention : jrn-013#q1.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-10-20 · Le super agent est le seul agent de la conversation : il prend la voix des autres agents de la méthode selon la demande et exécute leurs skills ; l'invitation d'un membre dans une conversation est de la tranche partagée.
  - Raison : Décisions du product owner d'agf-studio [déclaré] (2026-10-20) : prd#d34 (un seul agent, la voix des autres) et prd#d32 (deux tranches). Écart avec la méthode, où le Supervisor n'écrit aucun artefact (agf-method/help/agents.md) : porté par la configuration d'agf-method de l'espace (adr-056) et remonté en feedback à agf-method.
  - Alternatives écartées : Un sélecteur d'agent : écarté par le product owner.
  - Décidé par : product owner d'agf-studio
