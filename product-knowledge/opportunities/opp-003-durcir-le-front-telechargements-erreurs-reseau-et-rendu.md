---
id: opp-003
type: opportunity
title: "Durcir le front : téléchargements, erreurs réseau, cohérence visuelle et pages publiques"
status: dropped
template_version: 2
capabilities:
  - cap-consultation
  - cap-audit
  - cap-acces
kpis: []
---

# opp-003 · Durcir le front : téléchargements, erreurs réseau, cohérence visuelle et pages publiques

## Besoin

Les revues de code ont relevé, côté interface, des défauts réels mais jugés non bloquants : des échecs de téléchargement ou d'export qui ne disent rien à l'utilisateur, des écarts avec les tokens de design, un rendu approximatif du cockpit forensique et une page légale derrière l'authentification.
Les Lecteurs, Validateurs et Auditeurs ne doivent pas rester devant un bouton qui échoue sans message, surtout pour l'export forensique.
L'équipe de développement renvoie ces points à « un sprint de durcissement front » [document].

## Demandes

- **2026-09-07** · Revue de code (développement), BMAD-IHM · revue de code, Story 2.10 : les tailles de police du panneau de guide par rôle (18px/14px) sont codées en dur au lieu de venir des tokens de typographie du projet ; « incohérence de style mineure, pas un défaut fonctionnel ». [document]
- **2026-09-07** · Revue de code (développement), BMAD-IHM · revue de code, Story 2.10 : les décalages de positionnement du panneau (CDK Overlay) et sa hauteur maximale sont codés en dur plutôt qu'en tokens `--space-*` ; cela « nécessite une petite réflexion de conception (lire la valeur du token en TS) ». [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.4 : `breakReason` est déclaré côté front mais jamais exposé par le backend, si bien que la ligne « Raison » de la modale d'alerte de rupture de chaîne ne s'affiche jamais ; à combler si l'Auditeur doit voir le détail exact de la rupture. [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.4 : le téléchargement d'un blob n'a pas de try-catch autour de `URL.createObjectURL`/`anchor.click`, ni de validation de taille ou de type MIME, et l'extraction du nom de fichier ignore `filename*=` (RFC 5987) ; risque jugé limité, « à traiter lors d'un sprint de durcissement front ». [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.5 : sans `@angular/cdk-experimental`, la hauteur de ligne du défilement virtuel est estimée ; « un commentaire déplié peut légèrement chevaucher la ligne suivante au-delà de 50 entrées » (dégradation visuelle mineure). [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.5 : `downloadForensicExport()` n'a ni `catchError` ni message d'erreur utilisateur en cas d'échec réseau ; « à corriger dans la prochaine passe sur ce fichier ou lors d'un sprint de durcissement front ». [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.5 : `artifact.model.ts` porte des champs de la Story 3.10 (`validationStatus`/`approvedBy`) ajoutés dans le commit de la 4.5 ; « à revalider si Story 3.10 est amenée à modifier ces mêmes champs ». [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.7 : le bandeau « dépôt Git source temporairement inaccessible » prévu en vue artefact (Story 1.8, critère 4) n'a aucun composant dédié ; « à vérifier/implémenter si un audit UX futur constate son absence réelle ». [document]
- **2026-09-23** · Revue de code (développement), BMAD-IHM · revue de code, Story 5.4 : la section EULA de la page « À propos » reste derrière l'authentification, alors qu'« un EULA est habituellement consultable avant authentification » ; à réévaluer si la Conformité exige un accès public. [document]

## Disposition

Abandonnée le 2026-10-20 : le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la demande relevait de la gouvernance de BMAD-IHM, qui n'est plus la direction du produit (inbox/cadrage-agf-studio-2026-10-20.md, section 2).

## Décisions

- **d1** · 2026-10-20 · Passage au statut dropped confirmé : La section Disposition donne la raison.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
