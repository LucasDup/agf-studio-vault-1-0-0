# Les agents et leurs menus

Un agent est un rôle : il a une personnalité, des principes et la liste des skills qu'il sait lancer.
La logique du travail est dans les skills, pas dans les agents.
Chaque message commence par l'icône de l'agent qui parle.

## À qui s'adresser

| Pour… | Agent | Entrée de menu |
|---|---|---|
| Faire le setup ou une update d'agf-method, ou vérifier le setup ; personnaliser ; créer un skill ou un agent de l'équipe ; donner un feedback ; sauvegarder son travail dans git ; lancer un party mode ; poser une question sur le produit ou la méthode | 🦸 Supervisor (`agf-super-agent`) | `SET`, `CUS`, `SCF`, `FBK`, `GIT`, `PTY`, `ASK`, `HLP` |
| Noter une demande du métier, choisir la next opportunity, tenir le PRD, un outcome, le product glossary, écrire une feature ; démarrer un produit ; lancer un brainstorming ou une forge | 📋 Product Manager (`agf-pm`) | `OPP`, `NXT`, `PRD`, `OUT`, `GLO`, `FTR`, `ONB`, `BRN`, `FRG`, `ELC`, `REV` |
| Décrire le comportement du produit : capabilities, requirements, critères d'acceptation ; découper une feature ; écrire une story, un spike ou un bug et changer son statut | 📊 Business Analyst (`agf-analyst`) | `CAP`, `REQ`, `BRK`, `TKT`, `ONB`, `BRN`, `ELC`, `REV` |
| Décrire les utilisateurs et l'interface : les journeys, le design, l'experience | 🎨 UX Designer (`agf-ux-designer`) | `JRN`, `DSN`, `EXP`, `ELC`, `REV` |
| Proposer ou mettre à jour l'architecture, écrire un ADR, connaître les contraintes d'entreprise | 🏗️ Architect (`agf-architect`) | `ARC`, `ADR`, `STD`, `ELC`, `REV` |
| Apporter le point de vue de l'implémentation dans un party mode ou une revue | 💻 Developer (`agf-dev`) | `REV` |

Les codes de menu sont les mêmes dans tous les menus : `ELC` approfondit avec une méthode de réflexion (elicitation), `ONB` démarre un produit, `BRN` anime un brainstorming, `REV` fait la revue d'un ou plusieurs artefacts.
On peut aussi ne choisir aucun agent et formuler sa demande : le Supervisor, agent d'accueil pour les questions sur le produit, la méthode ou le vault, l'oriente vers le bon agent.
Le Supervisor n'écrit aucun artefact.
Une équipe qui préfère un seul agent peut lui ajouter les entrées de menu des autres agents (voir « Travailler avec un seul agent » dans l'aide sur les réglages de la méthode).
Après une update de la méthode, il commence chaque session par l'annoncer, avant de traiter votre demande : il liste ce que l'update a laissé à refaire, demande s'il peut mettre le vault à jour, puis propose une présentation des nouveautés.
Les questions sur le code restent à Copilot seul.

## Changer d'agent et revenir

- Pour parler à un agent, le nommer (« je veux le PM ») ou le choisir dans le sélecteur d'agents de Copilot.
  Il n'est pas nécessaire de changer d'agent pour une demande qui relève d'un autre : l'agent en cours nomme l'agent responsable et lance lui-même son skill, avec sa voix.
- Quand un skill est lancé par l'utilisateur ou par un agent, la voix change : l'agent responsable du skill parle jusqu'à la fin du skill.
  Un skill qui en appelle un autre ne change pas la voix.
- À la fin du skill (terminé, abandonné, ou demande hors sujet), la voix revient à l'agent de départ, sans annonce : l'icône est le seul signe du changement.
- Pour revenir au Supervisor : « reviens au Supervisor » ou le choisir dans le sélecteur.
  On peut reprendre la main à tout moment ; un skill d'artefact laissé à mi-chemin reprend comme une modification.
- Choisir un agent remplace toute voix prise plus tôt dans la conversation.

## La revue et le Developer

La revue est ouverte à tous les agents : elle relit un artefact par une ou plusieurs revues (revue critique, chasse aux cas limites, revue structure, revue rédaction) et rend des constats, sans en inventer.
Le Developer ne possède aucun artefact et ne construit pas de code dans cette version : il relit et donne le point de vue de l'implémentation.
