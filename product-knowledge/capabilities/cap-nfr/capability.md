---
id: cap-nfr
type: capability
title: Non-functional requirements du produit
status: active
template_version: 3
---

# cap-nfr · Non-functional requirements du produit

## Finalité

**Intention :** agf-studio tient, pour tous ses utilisateurs et dans toutes ses capabilities, les qualités qui contraignent toute évolution : il lit un vault par les scripts d'agf-method, son interface est en français et accessible, une page s'ouvre vite, un agent répond sans faire attendre, la plateforme est disponible, et les jetons, les conversations et les espaces sont protégés.

**Réussite :** Chaque requirement non-functional du produit porte un seuil chiffré et sa méthode de vérification.

## Frontière

**Inclut :**

- La lecture d'un vault uniquement par les scripts d'agf-method.
- La langue de l'interface : le français.
- L'accessibilité de l'interface.
- Le temps d'ouverture d'une page et le délai de réponse d'un agent.
- La disponibilité de la plateforme.
- La sécurité de la plateforme : isolation des sessions d'agents, secrets jamais exposés, chiffrement en base et en transit, en-têtes HTTP, intégrité du vault à la fusion.

**N'inclut pas :**

- Toute qualité propre à une seule capability : elle va dans cette capability.
- La chaîne de preuve, la rétention, la copie WORM, le chiffrement du journal et les scénarios d'acceptation réglementaires de l'ancienne direction : ils ne font plus partie du produit (voir `prd#d2`).

## Contraintes

- agf-studio lit un vault par les scripts d'agf-method quand ils existent ; l'analyse du frontmatter ne sert qu'au rendu (source : `prd#d5`).
- Le design system « Agentic Factory » remplace à titre exceptionnel celui de l'entreprise (source : `prd#d6`, `design#q1`).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`inbox/cadrage-agf-studio-2026-10-20.md`, décisions 6 et 8) `[déclaré]`
- Contraintes d'entreprise : aucun seuil d'accessibilité (recherche « accessibilité » sans résultat) et aucun seuil de performance chiffré (recherche « performance » : listes de contrôle de revue de code seulement) `[document]` : non documenté dans les contraintes d'entreprise.

## Décisions

- **d1** · 2026-10-20 · `cap-nfr` est un identifiant réservé, jamais retiré
  - Raison : Le produit aura toujours des exigences non-fonctionnelles ; il n'est jamais retraité ou fermé.
  - Décidé par : analyste
- **d2** · 2026-10-20 · La capability est réécrite pour agf-studio le 2026-10-20 : elle porte les qualités de tout le produit (lecture d'un vault par les scripts d'agf-method, interface en français, accessibilité au clavier et au lecteur d'écran, ouverture rapide d'une page), à la place des NFR de l'ancienne direction.
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, inbox/cadrage-agf-studio-2026-10-20.md), réorientation prd#d2. Ce qu'on abandonne : les seuils de la chaîne de preuve, de la copie WORM et de la reprise après sinistre du journal.
  - Décidé par : exécution headless
- **d3** · 2026-10-20 · Le squelette réécrit le 2026-10-20 est approuvé au titre de l'analyste par le coordinateur, faute d'analyste dans la boucle ; le product owner relit.
  - Raison : Revue 06r, constat 3 : une capability `active` suppose un squelette approuvé.
  - Décidé par : coordinateur
- **d4** · 2026-10-20 · Les seuils de performance, d'accessibilité, de réponse d'un agent et de disponibilité suivent les standards du marché : Core Web Vitals « bons » au 75e centile (req-037), WCAG 2.2 niveau AA (req-038), limites de temps de réponse de Nielsen (req-039), 99,5 % de disponibilité mensuelle (req-040).
  - Raison : Consigne du product owner d'agf-studio [déclaré] (2026-10-20) : « utilise les standards du marché » ; ces points sont non documentés dans les contraintes d'entreprise ; seuils vérifiés sur le web [document] (web.dev et corewebvitals.io, EN 301 549 v4.1.1, nngroup.com, uptime.is). Répond à cap-nfr#q3 et cap-nfr#q4.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-10-20 · Les seuils de performance et de disponibilité (req-037, req-039, req-040) se jugent sur le déploiement partagé ; dans la tranche locale, req-039 est mesuré sans seuil bloquant et req-037 et req-040 ne s'appliquent pas ; les requirements de sécurité (req-031 à req-036) et l'accessibilité (req-038) s'appliquent dès la tranche locale.
  - Raison : Revue du MVP par le coordinateur, acceptée par le product owner d'agf-studio [déclaré] (2026-10-20) : une disponibilité mensuelle et des Core Web Vitals au 75e centile n'ont pas de sens sur un poste, alors que l'isolation des sessions et les secrets conditionnent la conception dès la première feature ; tranches : prd#d32.
  - Décidé par : product owner d'agf-studio
- **d6** · 2026-10-21 · [déclaré] (product owner d'agf-studio, 2026-10-21) req-031 à req-040 décrivent des cibles du produit et non son comportement actuel, aucune story ne les prouvant encore ; le product owner les voulait proposed, mais transition.py refuse active vers proposed (seul retired est permis depuis active), donc leur statut reste active et n'est pas modifié à la main. La tranche locale applique req-031, req-032, req-033, req-036 et req-038 comme contraintes de ftr-002 et de ftr-003 (cap-nfr#d5) ; leur statut suivra la règle de la méthode quand une story prouvera chacun.
  - Raison : Le product owner veut que ces requirements soient proposed jusqu'à ce qu'une story prouve chacun (features vides, aucun ticket done) ; la méthode ne permet pas de revenir de active à proposed et un requirement de cap-nfr est active dès sa fusion (agf-capability, Requirement). Cette décision garde la lecture honnête sans éditer un statut à la main. Un requirement non prouvé reste lisible comme cible grâce à cette entrée.
  - Alternatives écartées : Retirer (retired) puis recréer chaque requirement en proposed : écarté, cela perd les identifiants cités par ftr-002 et ftr-003. Éditer le statut à la main : interdit.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)

## Questions ouvertes
