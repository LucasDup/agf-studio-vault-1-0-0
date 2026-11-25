# Usage log, feedbacks et pseudonymisation

## Ce qui est enregistré

Trois sortes de logs sont enregistrées dans `agf-method/logs/`, sur votre poste : elles ne sont pas sauvegardées dans git (D80).

- **L'usage log** (`logs/usage/`), un fichier par personne pseudonymisée et par jour : le skill ou l'agent utilisé, les commandes, le résultat d'un skill (terminé, abandonné, l'ID de l'artefact créé ou mis à jour), les problèmes rencontrés (fichier custom invalide, prérequis manquant, erreur de script).
  La durée d'un skill se calcule en comparant ces enregistrements.
- **Les feedbacks** (`logs/feedback/`), un fichier par feedback : la date, l'auteur pseudonymisé, le skill, l'agent, la version, l'artefact concerné, et votre commentaire.
  Chaque feedback note aussi la structure du vault : le nombre d'artefacts de chaque type et de chaque statut, jamais leurs titres, leurs noms ni leur contenu.
  Après un skill, la méthode peut poser deux questions rapides (« utile ? », « temps ? ») ; elle ne les pose que quelques fois par personne.

- **Les snapshots** (`logs/snapshots/`), un fichier par personne pseudonymisée et par jour, écrit au plus une fois par jour : pour chaque type et chaque statut d'artefact, le nombre d'artefacts, le nombre de mots et les dates de modification la plus ancienne et la plus récente.
  Jamais un titre, un nom, un chemin ni un contenu.

Le contenu de vos documents n'est pas enregistré.
Pour chaque demande envoyée dans VS Code ou Copilot CLI, le LLM, le nombre de tokens et les crédits sont enregistrés, jamais le contenu ; `agf-method logs usage` les lit et affiche la consommation par session, par skill (attribution approximative par tour) et par agent.

## La pseudonymisation, dite simplement

L'auteur n'est jamais écrit en clair : c'est un code de 12 caractères, calculé à partir de l'adresse courriel de votre identité git.
C'est une pseudonymisation, pas une anonymisation : quiconque détient la liste des courriels de l'entreprise peut recalculer le code et retrouver la personne.
La protection est que les logs sont lus de façon agrégée, jamais pour suivre une personne.

## Donner un feedback

Dire au Supervisor « j'ai un feedback sur la méthode » (`FBK`, skill feedback) : ce qui aide, ce qui gêne, une idée.
Les feedbacks sont extraits à la main par les responsables de la méthode.
