# D'une demande aux stories

Le chemin d'une demande jusqu'aux stories passe par l'opportunity, la feature et le découpage.

## Par où commencer

Après le setup, le Supervisor demande : « un nouveau produit », « un produit déjà existant » ou « en discuter d'abord » ?

- **Un nouveau produit** : le PM démarre le produit (skill onboarding, « Démarrer un produit ») : il demande ce que vous avez déjà, écrit le PRD, puis le Business Analyst écrit les premières capabilities.
- **Un produit déjà existant** : le PM le démarre de la même façon (`progressive-documentation.md`), en lisant aussi le code des repositories.
- **En discuter d'abord** : le Supervisor répond à vos questions sur la méthode ou sur le produit, et reproposera les trois réponses quand vous serez prêt.

## Les étapes

1. **Une demande arrive** (une demande du métier, un irritant, un compte rendu d'atelier) : le PM la note comme opportunity, avec qui l'a demandée (rôle et organisation, jamais le nom), quand, un court extrait et une échéance éventuelle.
   Une demande sur le même besoin s'ajoute à l'opportunity existante.
   Pour « noter une demande » (un titre et une demande), le PM prend le chemin léger : il lit le seul template, écrit, vérifie et sauvegarde, et l'enrichissement vient plus tard, sur demande.
2. **Une idée à travailler** : le PM lance un brainstorming ou une forge, et l'idée retenue devient une opportunity.
3. **Le comportement du produit** : le Business Analyst écrit les capabilities et leurs requirements.
   Un requirement décrit un comportement : une phrase « Quand …, le système doit … » et ses critères d'acceptation « Étant donné, Quand, Alors ».
   Le comportement actuel est écrit `active`, avec sa provenance ; le comportement voulu est écrit `proposed`.
4. **Les utilisateurs et l'architecture** : l'UX Designer écrit les journeys, puis le design et l'experience quand l'interface compte, l'Architect écrit l'architecture et ses décisions.
5. **Les contraintes de la maison** : l'Architect consulte les contraintes d'entreprise et les cite avec leur version.
6. **Choisir la next opportunity** : le PM peut demander « quelle est la next opportunity ? » (skill next opportunity).
   Le classement s'appuie sur les preuves (combien d'organisations ont demandé, et depuis quand), l'échéance la plus proche et l'impact attendu ; il montre ses raisons et n'écrit rien.
7. **La feature** : le PM écrit la feature (skill feature), l'unité de changement (en Jira, une epic) : pourquoi, résultat attendu, périmètre (dans, hors, contraintes), 3 à 6 contrôles « terminé quand », décisions et questions ouvertes.
   Les opportunities dont elle vient sont `promoted` (calculé).
   La feature ne recopie pas les requirements : le Business Analyst les écrit `proposed`, rattachés à la feature qui les livre.
   Cet ordre est celui d'une conversation : en exécution headless l'ordre s'inverse, car `agf-feature` refuse une feature sans requirement `proposed`. Le Business Analyst écrit d'abord les requirements `proposed` (sans feature), puis le PM écrit la feature qui les regroupe et la rattache à chacun.
   Dans une feature, `depends_on` liste les features qui doivent être livrées avant elle : un prérequis dur, jamais un simple ordre de livraison, qui se lit dans la roadmap.
   Quand elle crée ou change une interface, fournie ou consommée, l'Architect écrit le changement dans le dossier `contracts/` de la feature et le liste dans son tableau « Évolutions d'interface » (skill architecture) ; le Developer, l'UX Designer, le PM et l'Architect le confirment avant que la feature soit `ready`.
8. **La feature est `validated`** quand sa checklist et celles de ses requirements passent, et qu'une revue critique a eu lieu ; l'Architect la relit seulement si elle touche l'architecture.
9. **Le découpage** : le Business Analyst coupe la feature `validated` (skill breakdown) en stories, spikes et bugs, en lisant l'architecture et le code de tous les repositories déclarés.
   Chaque ticket dit de quels autres il dépend (`depends_on`, ses prérequis) : un prérequis réel, jamais l'ordre de construction.
   Pour chaque évolution d'interface de la feature, la première story l'applique dans le repository qui possède l'interface ; les stories qui la fournissent ou la consomment en dépendent.
10. **Le contrôle de couverture** : chaque critère d'acceptation des requirements de la feature doit être cité par au moins une de ses stories.
    Un requirement d'un autre `slice` que celui de la feature est ignoré par ce contrôle.
    La feature ne passe `ready` que si ce contrôle réussit et que le PM l'accepte pour le build (skill feature, intention « Accepter ») : une décision de la feature porte `Verdict : acceptée`, la feature et ses stories passent `ready` ; un refus la repasse `validated` et dit quoi corriger.
11. **Le suivi** : le PM ou le Business Analyst change les statuts des tickets sur demande ; la feature est `done` quand tous ses tickets sont `done` ou `dropped`, que ses décisions valables pour tout le produit sont reportées dans le PRD ou l'architecture et qu'aucune question n'est ouverte.
    Ses requirements deviennent alors `active`.

Une story, un spike ou un bug sans feature va dans `product-delivery/backlog/`.
La revue (`REV`) est disponible auprès de chaque agent pour relire un ou plusieurs artefacts ; elle ne se lance pas d'elle-même sur ses propres modifications.

## Quand écrire un requirement

- Pour un comportement actuel : quand on y touche, pas avant (voir `progressive-documentation.md`).
- Pour un comportement voulu : quand une évolution en a besoin, jamais pour « tout spécifier » d'avance.
- Les non-functional requirements de tout le produit (performance, sécurité…) vont dans la capability réservée `cap-nfr`.

Les gates `ready` et `done` sont dans `artefacts.md`.
