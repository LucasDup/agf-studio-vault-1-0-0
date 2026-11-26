---
id: adr-045
type: adr
title: "La session charge les skills de la méthode depuis le paquet installé et garde agf-git désactivé, refusé et illisible"
status: proposed
template_version: 1
kind: decision
supersedes: null
accepted_on: null
decided_by: "Product owner d'agf-studio, décision du 2026-11-26 ; texte rédigé par exécution headless, à accepter après revue indépendante"
review_before: null
---

# adr-045 · La session charge les skills de la méthode depuis le paquet installé et garde agf-git désactivé, refusé et illisible

## Porte sur

agf-studio-back (`SessionConfigFactory`, `HeadlessPermissionPolicy`, attestation de l'image de session), cap-super-agent, cap-administration, ftr-011 ; adr-020

## Empêche

Une session sans skill de la méthode, donc sans `agf-setup`, parce que `setup` n'écrit plus de dossier `.github/skills/` dans un vault à la 1.0.0 : les skills ne sont plus que dans le paquet de la méthode, installé dans l'image. Une règle d'adr-020 fausse à la 1.0.0 (« absent des skills chargeables ») que plus personne ne peut appliquer, avec un `agf-git` présent dans le paquet que l'agent pourrait activer ou lire. Deux builders qui désignent chacun un lieu différent pour les skills, ou qui laissent la lecture du dossier du paquet s'étendre à `agf-git`.

## Règle

**Une décision du product owner d'agf-studio, prise en session le 2026-11-26** : la session charge les skills de la méthode depuis le dossier du paquet installé dans l'image (question 12, option A de la mesure 26). [déclaré]

- **Dossiers de skills de la session**, dans cet ordre : le dossier du paquet, `/opt/tools/agf-method/lib/python3.14/site-packages/agf_method/skills` dans l'image de session, puis `/work/.github/skills` pour les skills qu'une équipe ajoute à son vault. À nom égal, le premier dossier l'emporte : le skill de la méthode est chargé, la copie du vault est ignorée.
- **`agf-git`** est listé par le paquet ; il est désactivé dans la configuration effective de la session (`setDisabledSkills`) ; une session où il est listé et non désactivé est refusée (`verifyLoaded`, une valeur absente compte comme activé) ; la politique de permission des pods laisse l'agent lire le dossier du paquet, sauf `agf-git`, y compris par un chemin en `..` ; les commandes de sauvegarde de la méthode restent refusées.
- **Attestation** : celle de l'image de session échoue quand le dossier du paquet n'est pas celui que le back end attend, ou quand `agf-setup/SKILL.md` y manque.

### Ce que cet adr change dans `adr-020`, qui reste `accepted` pour le reste

Selon architecture#d122 :

- `adr-020`, « agf-git désactivé » : « Il l'est dans la configuration effective de la session et absent des skills chargeables » devient la règle « `agf-git` » ci-dessus : listé, désactivé, refusé s'il est activé, illisible pour l'agent. La seconde moitié n'est plus vraie à la 1.0.0.
- `adr-020`, « Permissions » : « Il approuve `read` dans `vault/` et `code/` » vaut aussi pour le dossier du paquet des skills, hors `agf-git`.
- `adr-020`, « Versions épinglées, vérifiées au démarrage » : la vérification au démarrage compte aussi les deux contrôles de l'attestation ci-dessus.

Restent en vigueur, tels qu'écrits : un agent et plusieurs voix, le reste des permissions (`write` dans `vault/` seul, exécutables `agf-method` ou `uv` épinglés), « Le filtre n'est pas le confinement », le reste de « agf-git désactivé » (sauvegardes refusées, commits, push et fusions par l'auxiliaire git) et les versions épinglées.

## Pourquoi

[déclaré] Product owner d'agf-studio, 2026-11-26. La 1.0.0 n'écrit aucun skill dans le vault (CHANGELOG d'agf-method 1.0.0, `setup`) ; l'image de session porte les 22 skills dans le paquet [observé] (mesure 26 de la coordination, (a)). Le CLI de l'image (1.0.102) n'en voit alors que deux, intégrés, et `verifyLoaded` refuserait la session [observé] (mesure 26, (b)). Le dossier du paquet accepté comme dossier de skills, avec `agf-git` listé et désactivé, est mesuré sans identifiants [observé] (mesure 33, § 3 ; branche `build/method-1.0.0` du back end, `5ef87df`, `2bb31be`, `c7dfb71`, revue `merge` du rapport 33-review). À nom égal, le premier dossier gagne [observé] (mesure 33, contrôle 3) : un skill du vault qui porte le nom d'un skill de la méthode ne la remplace pas ; une équipe qui voudrait en surcharger un ne le peut pas avec cet ordre.

Le paquet de `agf-git` ne livre que `SKILL.md` et `customize.toml`, aucun script [observé] (rapport 33-review) : lancer `uv run` sur son dossier n'exécute rien du skill ; le confinement reste celui du conteneur, comme adr-020 le dit.

Alternatives écartées : charger le dossier de plugin de la méthode par `--plugin-dir` (mesure 26, option B), qui demande une copie de la méthode dans l'image à tenir en phase avec le paquet et dont le mode serveur du CLI n'est pas mesuré ; garder la copie du vault, que la 1.0.0 ne livre plus.

**Non prouvé.** Aucune conversation connectée n'a tourné sur une pile 1.0.0. Sans identifiants, le CLI refuse l'agent configuré (`Custom agent 'agf-super-agent' not found`), à l'identique sur un vault 0.14.0, avec les anciens dossiers de skills comme avec les nouveaux : ce refus ne vient pas du lieu des skills, sa cause (connexion ou confiance) reste à établir (mesure 33, contrôles 1 et 2). Restent à voir dans la conversation connectée : que l'agent lise `agf-setup/SKILL.md` et un fichier voisin sans refus ; que le chemin que le CLI demande soit écrit comme celui qu'il liste ; le refus de la lecture d'`agf-git` ; qu'un skill d'équipe d'un autre nom soit toujours proposé depuis le vault (mesure 33, § « Left for the signed-in conversation »). Non tranché ici : le profil `local-ephemeral`, dont la politique refuse la lecture du dossier du paquet, et la lecture d'un skill du vault d'un nom proche (`agf-git-2`) que la vérification, exacte sur le nom, ne vise pas : c'est la confiance déjà accordée au contenu du vault.
