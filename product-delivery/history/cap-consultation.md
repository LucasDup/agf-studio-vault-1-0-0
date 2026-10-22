# Historique : cap-consultation

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

## Questions ouvertes

Origine : cap-consultation · dropped · - · - · r1
- **q1** · 2026-10-20 · dropped · Quel téléchargement d'artefact le Lecteur ou le Validateur a-t-il, et que doit-il afficher en cas d'échec ? La demande d'origine parle du téléchargement d'un artefact (opp-003), mais le front ne contient aucun téléchargement d'artefact : le seul téléchargement est l'archive de l'export forensique (bmad-ihm:frontend/src/app/core/artifact/artifact.service.ts, bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.ts) [observé]. Aucun requirement d'échec de téléchargement d'artefact n'est donc écrit ici ; l'échec de l'export est couvert dans cap-audit (req-012).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question sur un requirement et une opportunity de l'ancienne direction, retirés ou abandonnés par la réorientation en agf-studio (prd#d2, cadrage décision 4) ; la capability est réécrite pour agf-studio.

Origine : cap-consultation · dropped · - · - · r1
- **q2** · 2026-10-20 · dropped · À propos de req-013 : quel téléchargement porte aujourd'hui un nom non ASCII ? Le back end nomme l'archive forensique « forensic-export-<8 caractères>.zip » (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auditor/ForensicExportController.java) [observé] et le front ne lit que filename="..." (bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.ts) [observé] : aucun nom non ASCII n'existe aujourd'hui, le requirement est préventif. Le même décodage est dupliqué dans trois composants (cap-audit, cap-administration). La RFC 5987 est remplacée par la RFC 8187, à syntaxe identique pour ce paramètre [hypothèse].
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question sur req-013, retiré par la réorientation en agf-studio (prd#d2) : le téléchargement de l'archive forensique n'existe plus dans la direction du produit.

Origine : cap-consultation · answered · - · - · r1
- **q3** · 2026-10-20 · answered · Quel code couleur donne-t-on aux statuts des artefacts (active, in-progress, draft, retired, dropped…), tous types confondus ? Le cadrage ne cite que « actif » et « encore en cours » [déclaré] ; les couleurs relèvent du design d'agf-studio, avec le design system « Agentic Factory » (prd#d6).
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : cap-consultation#d3
  - Texte de la réponse : [déclaré] (product owner d'agf-studio, 2026-10-21) Le code couleur des pastilles de statut est celui que DESIGN.md donne, par ses familles de badges (composant cp2) ; ce n'est plus une question de cette capability.

Origine : cap-consultation · answered · - · - · r1
- **q4** · 2026-10-20 · answered · Quels champs du frontmatter s'affichent en tags, lesquels se masquent, et comment se présente un champ de lien ? Le cadrage dit « des petits tags, des pastilles » [déclaré] sans lister de champs ; req-017 pose le type et chaque ID d'un champ de lien en tags [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : cap-consultation#d4
  - Texte de la réponse : [déclaré] (product owner d'agf-studio, 2026-10-21) Les champs du frontmatter montrés en tags sont ceux que req-017 liste (le type, avec le statut en pastille) ; les champs de lien sont montrés en listes de liens (req-020, req-021), pas en tags.
