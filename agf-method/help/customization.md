# Personnaliser la méthode

## Deux couches

La méthode livre ses réglages par défaut : c'est la couche entreprise.
Le dossier `agf-method/custom/` est la couche produit : il est enregistré avec le vault et partagé par toute l'équipe.
Il n'y a pas de réglage personnel et pas de réglage pour une seule exécution.
Une update ne touche jamais à `custom/`.

## Ce qu'on peut changer

- **Un agent** : ajouter un principe, un fait à connaître, une entrée de menu, adapter son ton (`custom/agf-<agent>.toml`).
  Le fichier de l'agent est ensuite régénéré.
- **Un skill** : ses réglages prévus, par exemple des principes ou des sources à lire (`custom/<skill>.toml`).
- **Un type d'artefact** : ajouter une règle à sa checklist ou une ligne de contexte (`custom/artefacts.toml`).

## Ce qu'on ne peut pas changer

- Le template d'un artefact, les chemins et les noms de fichiers sont verrouillés : les artefacts gardent la même structure d'un produit à l'autre.
- L'équipe ne peut pas ajouter de type d'artefact.
- La configuration centrale (`config.toml`, le mode et les repositories) n'a pas de couche : le setup l'écrit une fois.
- Un réglage verrouillé ou supprimé est refusé, avec la raison.

## Comment faire

Demander au Supervisor (`CUS`, skill customize) : « ajoute un principe au PM ».
Il trouve le réglage, montre l'avant et l'après en français, attend un accord, écrit dans `custom/`, puis fait vérifier le fichier.
Un fichier invalide est mis de côté en entier et le Supervisor aide à le corriger (« corrige notre fichier custom »).

## Travailler avec un seul agent

Une équipe qui veut parler à un seul agent garde le Supervisor et lui ajoute les entrées de menu des autres agents, dans `custom/agf-super-agent.toml` : une entrée par skill, avec un code que le menu du Supervisor n'a pas encore (`PRD`, `REQ`, `TKT`…, les mêmes que ceux du rôle).
Un principe ajouté peut dire que le Supervisor est l'agent unique de l'équipe.
Ce qui change :

- Le Supervisor lance ces skills avec sa propre voix : le skill écrit l'artefact et en reste le seul auteur, le Supervisor n'en écrit toujours aucun lui-même.
- L'orientation ne change pas : une demande qui relève d'un type d'artefact va au skill de ce type, et la prochaine étape suggérée est toujours une seule.
- Les agents de rôle restent générés comme avant, et l'équipe qui les veut les garde ; elle choisit celui qu'elle ouvre dans le sélecteur.
- Les principes livrés du Supervisor restent en place, y compris le point sur la version de la méthode à l'ouverture de chaque session : un fichier de `custom/` ajoute, il ne retire rien.

## Ajouter ses propres skills et agents

L'équipe dépose ses skills dans `.github/skills/` et ses agents dans `.github/agents/`, à la racine du vault : le système les trouve en parcourant ces dossiers.
Leur nom ne peut pas commencer par `agf-`, préfixe réservé aux éléments livrés, les seuls remplacés à l'update.
Un agent de l'équipe est écrit à la main et n'est jamais généré ; il ne possède aucun artefact.
Pour les créer, demander au Supervisor (`SCF`, « crée un skill », « ajoute notre propre agent ») : le skill scaffold demande ce que le skill ou l'agent fait, l'écrit à partir des templates de la méthode, puis le valide.
Ce qui est créé appartient à l'équipe : une update ne le touche jamais, elle ne remplace que les éléments `agf-`.
Les skills livrés lisent le glossaire de la méthode (`agf-method/method-terms.md`) : un skill de l'équipe fait bien de le faire aussi.
