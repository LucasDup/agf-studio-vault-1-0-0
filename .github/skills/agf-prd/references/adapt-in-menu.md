# Concern scan et menu d'adaptation

Read only when a concern of the product calls for a section the PRD spine lacks, or when a validation asks whether one is missing.
Forked from the concern scan and the Adapt-In Menu of `bmad-prd`; model-facing, in English, and what the user reads stays French.

## Concern scan

As you read what the user gave you, name the concerns this product actually carries: compliance, integration density, operational SLAs, hardware constraints, public-API contracts, monetization, data governance, whatever applies.
The list is open: recognise what is there, do not classify into a fixed shape.
Probe the form factor when the sources do not state it (mobile, web, desktop, multi-surface, hardware, API).
The concerns decide which clusters below to pull in, and which sections to invent when no cluster names them.

## The spine is the default

`{skill-root}/artefacts/prd/template.md` is the spine: Finalité, Vision, Utilisateurs, Périmètre, Ce qui nous différencie, Décisions, Questions ouvertes.
Present it unless the product genuinely does not need a section, and drop one only for a reason a reviewer would agree with.
A section is added only when the PRD names a concern for it; never because it appears below, and never skip a concern because no cluster covered it.
Keep each added section short, name it well in French, and place it where it serves the reader.
The PRD stays high level: a section that would hold requirements, indicator formulas, journeys or technology choices belongs to its own artefact instead.

## Clusters

Section names are given in French; each is optional.

### Cross-cutting quality and shape (most non-trivial products)

- **Qualités transverses**: only the directions that bind the whole product, in one or two lines each; product-wide non-functional requirements are written as requirements of `cap-nfr` by the `agf-capability` skill, not here.
- **Contraintes** (safety, privacy, cost): one subsection per cluster that is a real concern.
- **Pourquoi maintenant**: when timing is load-bearing (a market shift, an enabler, a regulatory deadline); drop it when timing is incidental.

### Consumer or branded products

- **Ton et esthétique**: references, anti-references, voice and tone of any text the product generates.
- **Plateformes**: web, mobile, native, and what comes first.
- **Modèle économique**: free or paid, pricing assumptions, advertising policy.

### Enterprise initiatives

- **Parties prenantes et validations**: who signs off, at which stage (by role, never by name).
- **Risques et parades**: operational, security, business and reputational risks.
- **Intérêt économique**: quantified benefit, cost, payback; a measured change is an outcome, not a sentence here.
- **Contraintes d'exploitation**: SLAs, RTO and RPO, support tier, on-call expectations.
- **Intégrations et dépendances**: SSO, existing systems, data sources, downstream consumers.
- **Déploiement et conduite du changement**: phased rollout, training, internal communication.
- **Gouvernance des données**: residency, sovereignty, classification, retention.
- **Traçabilité des décisions**: formal provenance for regulated environments.

### Regulated domains

- **Conformité et réglementation**: whichever standards apply (RGPD, RGAA, PCI-DSS, SOC 2…).
  A standard of the company knowledge is read through the `agf-company-knowledge` skill and cited as a pin (`ck:<id>` and its version); what the corpus does not hold is « non documenté », never answered from memory.
  When a topic needs depth, move it to a requirement or an architecture decision and keep one line here.

## Length

Hobby and internal PRDs aim for one or two pages; launch products run as long as their concerns require.
The PRD checklist warns above about 3000 words of prose, decisions and questions apart: detail that does not earn its place in the narrative goes to the artefact it belongs to.
