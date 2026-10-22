---
digest_of: retour-ui-agf-studio-2026-10-23.md
source_sha256: 12d92b4661387393b4c3ba351d92a88190475a24dd98fdee5598d52ac157e9f5
digested: 2026-10-23
---
# Retour du product owner sur l'interface d'agf-studio

## Source

`inbox/retour-ui-agf-studio-2026-10-23.md`, note Markdown déposée par le coordinateur le 2026-10-23 ; digérée le 2026-10-23.

## Qui

- Le product owner, responsable de l'Agentic Factory : auteur de la demande.
- Le coordinateur : a déposé la note et résumé l'audit.

## Ce que dit le document

- Le product owner juge l'interface « horrible » et demande de lui donner un bon aspect (§ 1) `[déclaré]`.
- Le vault contient déjà un design complet ; le front construit n'en met en œuvre qu'environ 5 % (§ 2) `[observé]`.
- Aucun jeton, aucune police, aucune coque, aucune largeur maximale : tout s'affiche dans le style par défaut du navigateur (§ 2, constats transversaux) `[observé]`.
- Les écrans (accueil, aperçu, page d'un artefact, historique, états) s'écartent chacun du design, l'aperçu liste 308 artefacts en une seule page et l'historique montre le markdown brut (§ 2, constats par écran) `[observé]`.
- L'audit propose dix changements, du chargement des jetons et des polices jusqu'à l'accueil (§ 2) `[hypothèse]`.

## Pistes

- Une feature d'interface qui charge d'abord les jetons et les polices, puis la coque et la pastille, puis chaque écran.
- Des décisions du design sur la bibliothèque de composants, les polices, la liste des apparences « vues partout » et le chargement ; une décision de l'experience sur la liste plate.

## Questions ouvertes

- Ce que le product owner appelle « bon aspect » et ce qu'il trouve « vu partout » n'est pas dit.
- Les écrans qui le gênent le plus ne sont pas nommés.
