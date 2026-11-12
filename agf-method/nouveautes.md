# Nouveautés d'agf-method

Ce que chaque version change pour celles et ceux qui travaillent dans le vault, la plus récente d'abord.
Le super-agent s'en sert pour présenter, en peu de mots, ce qui a changé depuis la dernière fois.

## 0.14.0

Pour noter une demande, l'agent propose un chemin léger : quelques minutes suffisent, avec peu de lectures et de commandes.
La taille d'un document se mesure maintenant en mots, sans compter les décisions ni les questions ouvertes ; un document aux lignes courtes n'est plus signalé à tort.
Le contrôle de cohérence prévient moins souvent : il laisse de côté les décisions et les questions déjà enregistrées, et lit en entier un titre contenant des guillemets imbriqués.
Une installation depuis un repository reste cohérente : un package dont le code est en avance sur sa version est détecté avant d'être livré.

## 0.13.0

Les anciens indicateurs de résultat deviennent des outcomes : une mise à jour convertit ceux de votre vault, et les cibles chiffrées passent dans le tableau « Outcomes » du PRD.
Une opportunity a maintenant les statuts `new`, `exploring`, `validated` ou `dropped`, un horizon (`now`, `next`, `later`) et des sections pour consigner ses options et ses essais. Une opportunity `parked` devient `exploring`, à l'horizon `later`.
Le PRD porte la stratégie du produit, ses obligations et ses cibles, et une commande affiche la roadmap : `now`, `next`, `later`.
Une feature peut dire quelle opportunity elle livre et quel budget en jours elle se donne ; l'opportunity doit être `validated` pour que la feature passe `ready`.
La section Interfaces de l'architecture devient une carte des échanges avec les autres applications, et le glossaire peut contenir un modèle conceptuel.
Certaines étapes de la mise à jour restent à faire à la main : la mise à jour les liste à la fin.

## 0.12.0

Les captures d'écran, exports et PDF de moins de 5 Mo se déposent dans `inbox/captures/` : ce dossier est versionné avec le vault, donc chaque clone et chaque run de l'usine les reçoit. Un fichier plus gros est refusé par le contrôle de cohérence.
Une mise à jour ajoute la ligne `!inbox/captures/**` au `.gitignore` du vault, et la sauvegarde des artefacts l'enregistre (hors mode embedded, où ce fichier est celui de l'application).
Une story peut dire dans un champ `fixtures` quelles données la pile ne produit pas encore, et un critère d'acceptation dont la parenthèse de l'identifiant dit plus est lu en entier.

## 0.11.2

Les lecteurs de documents Word, PowerPoint, Excel et PDF s'installent maintenant avec la méthode, depuis l'index de packages de l'entreprise.
Si cet index ne répond pas, l'installateur le dit et installe la méthode sans eux : relancez-le quand il répond.
Sans les lecteurs, l'agent vous dit que ces fichiers de l'inbox ne peuvent pas être lus, au lieu d'une erreur technique.
Une machine installée avec la version 0.11.0 ou 0.11.1 doit relancer l'installateur du nouveau zip pour les recevoir.

## 0.11.1

Le setup ajoute au vault une pré-configuration de VS Code qui limite ce que les agents lancent sans vous demander : les commandes de la méthode et l'identité git du vault.
Si votre équipe a déjà un fichier de réglages, il est complété sans changer vos valeurs ; un fichier que le setup ne sait pas lire est laissé tel quel et signalé.
La documentation des artefacts est revue : une page par famille explique ce que veut dire chaque statut, qui le fait passer et ce qui le déclenche.
Une autre page montre comment les artefacts sont reliés, avec un schéma complété.

## 0.11.0

La méthode n'est plus un dossier de scripts dans le vault : c'est une commande unique, `agf-method`, installée sur le poste et mise à jour avec la méthode.
Les échanges entre l'agent et le vault en sont simplifiés.
À savoir : la mise à jour supprime l'ancien dossier `agf-method/scripts/` du vault, y compris les fichiers que l'équipe y aurait ajoutés.

## 0.10.1

La gestion des interfaces est simplifiée.
Dans le tableau « Évolutions d'interface » d'une feature, on peut citer un fichier d'interface sous la forme `interfaces/<fichier>`.
Le contrôle le retrouve dans le dossier `interfaces/` de l'architecture, où est gardée la copie de l'API consommée, et ne le refuse plus.

## 0.10.0

L'architecture est mieux structurée et plus simple à utiliser.
Elle intègre maintenant les interfaces (API) de l'application, fournies ou consommées, que l'on peut ensuite référencer ; elles sont rangées dans `architecture/interfaces/`.
Les « Contrats » deviennent des « Interfaces », et une opération d'une interface se cite sous la forme `<interface>#<opération>`.
Les repositories ne sont plus qu'un tableau de l'architecture, au lieu d'un fichier par repository.
La mise à jour supprime les anciens fichiers de repository, après vous avoir montré le plan et obtenu votre accord.

## 0.9.2

Il est maintenant possible de référencer un ADR dans un ticket.
Une décision enregistrée sur un ticket peut citer l'ADR sous lequel elle a été prise, même si cet ADR a été remplacé depuis ; le contrôle le signale alors par un simple avertissement, sans bloquer la sauvegarde.
Un ADR remplacé cité dans les critères ou les références d'un ticket `ready` reste une erreur.

## 0.9.1

Un vault installé avec une très ancienne version de la méthode (0.3.x) se met maintenant à jour d'un seul coup, sans erreur.
La mise à jour complète les requirements et les journeys, et remplace l'ancien statut calculé des opportunities.
Elle liste ce qu'elle ne peut pas décider seule : les personas, et un type d'artefact qui n'existe plus, sont à reprendre à la main.
Quand des mises à jour sont en attente, le statut de l'installation le dit au lieu de répondre qu'il n'y a rien à faire.

## 0.9.0

Cette version change des choses dans un vault existant, et la mise à jour le dit avant d'écrire.
Les templates de l'opportunity, du requirement, de la feature, de l'experience et du spike évoluent : le contrôle indique seulement les artefacts à remettre à jour, et les anciens restent lisibles.
Un fichier de preuve déposé dans l'inbox devient une source du produit, avec son auteur et sa date, et chaque fichier se promeut en une commande.
Un artefact avancé qui cite encore un fichier de l'inbox est signalé comme une erreur : il faut d'abord promouvoir ce fichier.
Les documents Word, PowerPoint, Excel et PDF de l'inbox sont lus comme du texte.
Un produit qui existe déjà trouve sa place dans les templates (ce qu'il a, ses sources, ses règles transverses) ; une norme non suivie a un seul lieu, une décision d'exception, et l'historique des décisions garde la date et le rôle de chaque déplacement.

## 0.8.6

Le vault est lu de plus près : les mots de statut et de rôle qui ne sont pas ceux de la méthode sont signalés, de même que les questions déjà tranchées par un requirement, ou posées sur un élément abandonné.
Le nom d'une vraie personne, dans un artefact ou dans un digest importé, est lui aussi signalé.
La mise à jour dit maintenant ce qu'elle n'a pas pu reprendre : les citations qu'elle n'a pas su convertir sont listées.

## 0.8.5

Le vault peut maintenant alimenter un écran ou un tableau de bord : un outil le lit en JSON, avec les artefacts, les liens entre eux et les formes d'identifiants.
L'historique d'un élément, et ce qui a changé entre deux versions, est à une commande.
Les statuts ont un genre, qu'un écran peut lire pour les regrouper.
Le travail à la main recule : les features d'un requirement se règlent par un script, un numéro n'est jamais réutilisé, et un titre corrigé renomme le fichier.
Une réponse ne ferme plus qu'un point d'une question, une capability sans journey le dit, et le classement des opportunities tient compte des requirements `proposed`.

## 0.8.4

Une feature qui était prête n'est plus bloquée quand ses requirements changent : elle repasse en brouillon, avec la raison notée, et ses stories de brouillon la suivent.
Le verdict du reviewer sur une story suffit pour confirmer ses lignes de contrôle et lancer les stories.
Le découpage place d'abord une story de mise en place, puis une story qui installe les fondations du design (couleurs, typographie, navigation) avant la première story d'écran.
La revue contrôle aussi une page dans son ensemble, et la description de l'architecture annonce les décisions et les repositories qu'elle écrit.

## 0.8.3

Le contrôle du vault donne moins de fausses alertes : la vérification du vocabulaire laisse de côté le code, les chemins et les citations, et un identifiant pris en exemple n'est plus compté comme un lien cassé.
Un critère retiré reste lisible et ne compte plus dans la couverture ; le citer en est signalé sans être une erreur.
Une feature ne devient `validated` que si les décisions d'architecture qu'elle cite sont acceptées ou relues, et le contrôle prévient quand elle en cite une qui a été remplacée.
Le nombre de décisions d'un produit est surveillé, et les tableaux abîmés comme les chemins de code qui n'existent pas sont signalés.

## 0.8.2

Les agents ne restent plus figés à attendre une réponse qui ne vient pas : quand un script n'a rien à lire, il le dit tout de suite.
Plusieurs questions se traitent d'un seul coup, et deux écritures en même temps ne se mélangent plus.
Une décision peut maintenant citer une décision d'architecture acceptée, et l'on garde la trace de qui a clos une question.
Le session log prend le nom que la demande lui donne, et l'enregistrement du vault ne sauvegarde que les fichiers qu'on a nommés.

## 0.8.1

Après une mise à jour de la méthode, le super-agent commence par vous le dire, quelle que soit votre demande : il liste ce que la mise à jour vous laisse à refaire, demande une seule fois s'il peut mettre le vault à jour, puis vous présente en quelques mots ce qui a changé depuis la dernière fois.
Le contrôle du vault donne maintenant une ligne de synthèse en premier et peut ne montrer que les erreurs, pour que les problèmes ne se perdent plus dans une longue liste.
Une session close peut redémarrer : son session log s'ouvre sur une nouvelle ronde datée, sans changer de nom.
Le session log accepte l'événement « capturé », que les skills utilisaient déjà.
Les exécutions sans personne savent quelle forme de recherche elles peuvent utiliser, et un verdict de review reste la seule décision qu'elles écrivent.

## 0.8.0

L'architecture et l'experience sont désormais des dossiers : chaque décision, chaque repository et chaque écran a son propre fichier et son propre statut.
La mise à jour range elle-même un vault existant de cette façon, après vous avoir montré ce qu'elle va faire.
Quand une décision en remplace une autre, l'ancienne passe à `superseded` et reste lisible.
Le skill setup raconte la mise à jour, et le vault garde la liste des changements.

## 0.7.0

Un ticket qui a une question ouverte ne peut plus passer à `ready` : la question se règle d'abord.
Le découpage compte à part les stories de contrat et de mise en place, et prévoit une story de mise en place pour chaque repository encore vide.
Le tableau des changements de contrat d'une feature dit quelle story applique chacun d'eux.
Chaque question ouverte porte maintenant son auteur, et un spike qui bloque des stories a un responsable.
Deux contrôles nouveaux signalent une story prête qui dépend d'un ticket encore en brouillon, ou qui s'appuie sur une décision remplacée.

## 0.6.10

Rien de visible pour vous au quotidien : la suite de tests de la méthode est plus petite et plus rapide.
Le Product Manager peut enregistrer son verdict sur une feature déjà en cours après un retour à la conception.
La référence à un standard de l'entreprise ne se confond plus avec la référence à un repository.

## 0.6.9

Un ticket bloqué ne repart que lorsque la question qui le bloquait est réglée.
Le démarrage et la fin d'une feature se décident désormais seuls, sans qu'une personne ait à les confirmer.

## 0.6.8

Rien de visible pour vous : une réponse automatique qui laisse un champ facultatif vide n'est plus prise pour une erreur.
Les exécutions sans personne ne s'arrêtent plus pour si peu.

## 0.6.7

Rien de visible pour vous : les tests tournent en parallèle, donc plus vite.
Le contrôle du vocabulaire repère mieux les mots à éviter, sans en voir là où ils n'ont rien à faire.
Le contrôle du vault accepte les fichiers d'historique et d'inbox qu'un skill vient d'écrire.

## 0.6.6

Un ticket est mis en `blocked` quand une question bloquante est ouverte.
La sauvegarde du vault gère maintenant un fichier renommé seulement par sa casse.

## 0.6.5

Les agents écrivent et relisent la trace d'une story, et les écrans de l'experience nomment les identifiants de test de leurs éléments.
Le verdict d'une feature s'écrit `accepted` ou `refused`.
Un avertissement apparaît quand une story liste le repository des tests d'acceptation.
Un ticket peut se faire reformuler une vérification de story sur demande.

## 0.6.4

Une story indique maintenant son rôle et ses repositories.
Le Product Manager peut donner son verdict d'acceptation d'une feature en mode automatique, et le verdict est relu tel quel.
Un repository de référence peut être déclaré en lecture seule.
Les revues citent chaque ligne de gate qu'elles confirment.

## 0.6.3

Les noms des types, des skills et des agents s'écrivent en anglais, et les documents vivants ont leur nom de fichier en majuscules.
La mise à jour réécrit pour vous les états des questions et les noms de fichiers concernés.
Les stories d'une feature se confirment d'un seul coup, et un changement de périmètre n'oblige plus à revalider la feature.
Les agents lisent les fichiers communs une seule fois par session, et les échanges sont plus fluides : le changement d'agent se voit par l'icône seule.

## 0.6.2

Les agents sauvegardent le vault sans demander, et terminent chaque réponse par une suite proposée.
Les résumés de l'inbox partent du contenu de chaque document.
Une reprise de session montre où vous en étiez, et les caches de Python restent hors de git.

## 0.6.1

L'installation ne vous demande plus d'installer VS Code ou Copilot CLI : un seul des deux suffit, et vous l'installez vous-même quand vous le voulez.
Le super-agent n'en installe jamais non plus.

## 0.6.0

Une feature est `validated` avant son découpage et `ready` une fois découpée et acceptée.
Une feature porte les changements de contrat qu'elle crée, que quatre rôles valident ensemble.
Les tests d'acceptation quittent le vault pour un repository à eux, et les critères suivent la grille de l'équipe de test.
Chaque type d'artefact a sa page d'aide qui montre son cycle de vie.

## 0.5.6

Rien de très visible : des finitions du build précédent.
Les confirmations de gate s'écrivent en français, une décision par confirmation.
Les écrans, états et composants de l'experience ont leur identifiant, que les tickets peuvent citer.
La clôture d'une version se fait par des outils, avec un seul tableau de suivi des travaux.

## 0.5.5

Deux nouveaux documents vivants : le design et l'experience, c'est-à-dire l'allure et le comportement du produit.
Ils s'écrivent avec l'UX Designer à partir des standards front-end de l'entreprise, les flux restant dans les journeys.

## 0.5.4

Un seul chemin guidé pour démarrer un produit, neuf ou existant.
L'installation regarde d'abord ce que contient le dossier avant de poser une question, et propose de se sauvegarder.
L'inbox passe à la racine du vault et se sauvegarde.
Le token Neurones est demandé avec un guide pas à pas, et l'architecture décrit le rôle de chaque repository.
Une feature peut démarrer d'un changement voulu, sans attendre une opportunity.

## 0.5.3

L'installation ne peut plus atterrir dans le mauvais dossier et ne pose plus de question sur les repositories.
Au démarrage, le Supervisor demande si vous commencez un produit neuf, reprenez un produit existant ou voulez discuter.
Un dossier où déposer vos fichiers, l'inbox, accueille ce que vous avez déjà, avec des résumés pour un produit existant.
Les chiffres d'usage restent sur votre machine.

## 0.5.2

Sur macOS, l'installation et la mise à jour sont aussi simples que sur Windows : un double-clic installe git, `uv` et jq, puis prépare le vault.
Cela vaut pour l'installation comme pour la mise à jour.

## 0.5.1

Le mot « repository » est employé partout, dans l'aide comme dans ce que les agents vous disent.
L'agent propose de sauvegarder votre travail dans git sur la branch principale, sans jamais nommer de branch ni demander de commit.
Le README commence par les agents.

## 0.5.0

Une feature est acceptée pour le build avant que ses stories ne passent à `ready`, et ses tests d'acceptation sont des fichiers `.feature` dans son dossier.
Le PRD, une feature ou une capability se terminent en un passage essentiel puis des passages facultatifs.
Les agents posent les questions une par une et montrent où l'on en est.

## 0.4.0

Les artefacts sont repensés en partant des requirements, avec un chemin guidé pour documenter un produit existant.
Chaque ligne de gate dit si elle est décidée par un script ou confirmée par une personne.
Les décisions et questions résolues vont dans un historique partagé, et le vault prend un snapshot chaque jour.
Cette version casse les vaults en 0.3.0 : il n'y a pas de migration.

## 0.3.0

Les onze skills du circuit d'une feature peuvent tourner sans personne.
Les agents sauvegardent l'avancement du vault, avec votre accord.

## 0.2.3

L'installation tient en une étape : elle ne demande que le dossier et se termine sur un message unique.
Le mode external devient le choix par défaut.
Chaque vault installé reçoit un README en français, et les agents se passent la main entre eux.
Un package plus ancien que celui du vault est refusé.

## 0.2.2

Rien de visible si tout allait bien : l'installation ne se bloque plus sur le client de l'éditeur, et VS Code est trouvé même hors du PATH.
L'installation n'affiche plus que les prérequis sur lesquels vous devez agir.

## 0.2.1

L'installateur Windows existe, y compris pour rejoindre un vault déjà installé.
Un vault external peut n'avoir aucun repository de code.

## 0.2.0

Le circuit d'une feature arrive : features, tickets, découpage en stories, revue et recherche de la prochaine opportunity.
Les scripts renumérotent les identifiants, renomment une capability et vérifient les standards de l'entreprise.
Un nouvel agent Developer et un skill pour créer ses propres skills et agents complètent la liste.

## 0.1.1

Chaque artefact a une section de décisions.
La capability `cap-nfr`, qui porte les non-functional requirements du produit, se crée par un script.

## 0.1.0

La première version, pour les équipes pilotes.
Elle apporte les agents, les skills et les templates d'artefacts de la méthode.
