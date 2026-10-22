# Historique : cap-nfr

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

## Questions ouvertes

Origine : cap-nfr · dropped · - · - · r1
- **q1** · 2026-10-20 · dropped · À propos de req-001 : que désigne « un vrai runner » (runner partagé de la banque, runner auto-hébergé) et sur quelle branche protégée la gate s'applique-t-elle ? Le job e2e:playwright existe, sans règle de branche et sans autorisation d'échec (bmad-ihm:.gitlab-ci.yml) [observé], mais le PRD note que la chaîne CI n'a pas tourné sur un vrai runner [document].
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question sur la gate de CI de l'ancienne direction (req-001, retiré par la réorientation en agf-studio, prd#d2) ; la capability est réécrite pour agf-studio.

Origine : cap-nfr · dropped · - · - · r1
- **q2** · 2026-10-20 · dropped · À propos de req-001#ac3 : la gate doit-elle échouer quand un scénario est ignoré ? Le scénario de l'export vérifiable s'ignore de lui-même quand la base du banc est injoignable (bmad-ihm:frontend/e2e/tests/acr/acr3-forensic-export-verifiable-offline.spec.ts, test.skip) [observé] et laisserait le job en succès. [hypothèse] le requirement pose que non.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question sur req-001#ac3, retiré par la réorientation en agf-studio (prd#d2) : les scénarios d'acceptation réglementaires ne sont plus dans le produit.

Origine : cap-nfr · answered · - · - · r1
- **q3** · 2026-10-20 · answered · Quel temps d'ouverture d'une page agf-studio vise-t-il (valeur, centile, taille de vault) ? Aucune source ne donne de seuil : le cadrage demande une expérience « fluide » [déclaré], et les contraintes d'entreprise ne chiffrent pas la performance du front [document] : non documenté. Aucun requirement non-functional n'est écrit tant que le seuil manque.
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non
  - Réponse : cap-nfr#d4
  - Texte de la réponse : Les seuils de performance, d'accessibilité, de réponse d'un agent et de disponibilité suivent les standards du marché : Core Web Vitals « bons » au 75e centile (req-037), WCAG 2.2 niveau AA (req-038), limites de temps de réponse de Nielsen (req-039), 99,5 % de disponibilité mensuelle (req-040).

Origine : cap-nfr · answered · - · - · r1
- **q4** · 2026-10-20 · answered · Quelle norme d'accessibilité agf-studio vise-t-il pour la manipulation au clavier et la lecture à l'écran (par exemple un niveau de WCAG ou le RGAA) ? Le cadrage ne la donne pas et les contraintes d'entreprise ne la couvrent pas [document] : non documenté dans les contraintes d'entreprise. Aucun requirement non-functional d'accessibilité n'est écrit tant que la norme manque.
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non
  - Réponse : cap-nfr#d4
  - Texte de la réponse : Les seuils de performance, d'accessibilité, de réponse d'un agent et de disponibilité suivent les standards du marché : Core Web Vitals « bons » au 75e centile (req-037), WCAG 2.2 niveau AA (req-038), limites de temps de réponse de Nielsen (req-039), 99,5 % de disponibilité mensuelle (req-040).
