---
id: adr-079
type: adr
title: "La session autorise les exécutables agf-method et uv épinglés sans autorisation globale"
status: superseded
template_version: 1
kind: decision
supersedes: adr-063
---

# adr-079 · La session autorise les exécutables agf-method et uv épinglés sans autorisation globale

## Porte sur

cap-super-agent, ftr-011, agf-studio-back

## Empêche

Une méthode 0.11 installée dans le vault mais absente du conteneur, ou un filtre de préfixe autorisant un autre exécutable ou une commande enchaînée.

## Règle

Le gestionnaire SDK approuve les outils natifs read dans le worktree et les montages de code en lecture seule, et write dans le seul worktree. Il ne demande aucune approbation interactive. Pour shell, la commande analysée doit être une seule invocation de l'exécutable exact `agf-method` ou `uv`, résolu vers le binaire épinglé de l'image. Un chemin absolu n'est admis que s'il désigne ce même binaire. Les opérateurs de composition, substitutions de commande, exécutions imbriquées par le shell et redirections vers un fichier sont refusés ; l'entrée standard littérale par here-string ou here-document cité est permise. Ni `agf-method-autre`, ni `uvx`, ni `sh -c`, ni préfixe de texte ne constituent une autorisation. Le refus explique en français la famille attendue. Ni --allow-all ni --allow-all-tools.

La famille uv permet les scripts de skills avec leur entrée standard ; elle n'est pas une barrière de sécurité contre le code exécuté. Le conteneur d'adr-067 reste le confinement : seul worktree inscriptible, code lié en lecture seule, aucun clone principal, aucun autre worktree, aucune clé de chiffrement, accès MongoDB ou credential GitLab. Les seuls secrets de session autorisés passent par stdin selon adr-064 et adr-067. Aucun changement de fournisseur, modèle ou facturation.

Le runtime épingle Copilot CLI 1.0.102, SDK Java 1.0.25, uv 0.13.6 et agf-method 0.11.0, versions de la méthode et du prototype examinés. L'image doit installer réellement agf-method ; le test de démarrage vérifie ces versions, la lecture des définitions du vault et une invocation structurée de la méthode. Une divergence refuse le démarrage avec une erreur explicite, sans installation flottante pendant une session.

agf-git est désactivé dans la configuration effective de la session et absent des skills chargeables ; les commandes de sauvegarde de la méthode sont refusées. Le contrôle de démarrage vérifie ces trois effets ; une simple instruction de prompt ne suffit pas. Les autres skills restent installés. Le backend reste seul auteur des commits, push et fusions (adr-048). Le profil et les credentials conditionnels d'adr-072 ne s'activent qu'avec leur tranche ftr-004.

## Pourquoi

Le prototype e76f2c4 charge les dossiers de skills et n'autorise que uv ; son image auditée ne contient pas agf-method. La méthode 0.11 emploie désormais cet exécutable. Une liste exacte couvre les appels nécessaires sans autorisation globale ; l'analyse shell évite d'élargir involontairement cette liste, sans confondre filtrage et confinement. Remplace uniquement adr-063 ; les autres décisions acceptées restent intactes.

## Depuis

2026-10-29

## Décidé par

Architecte, choix courants délégués par le product owner
