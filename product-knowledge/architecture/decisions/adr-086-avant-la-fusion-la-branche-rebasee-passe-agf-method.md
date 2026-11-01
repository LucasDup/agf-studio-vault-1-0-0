---
id: adr-086
type: adr
title: "Avant la fusion, la branche rebasée passe agf-method check, IDs en double compris ; la correction est proposée par le super agent et approuvée par l’utilisateur"
status: accepted
template_version: 1
kind: decision
supersedes: null
---

# adr-086 · Avant la fusion, la branche rebasée passe agf-method check, IDs en double compris ; la correction est proposée par le super agent et approuvée par l’utilisateur

## Porte sur

cap-super-agent, ftr-002, ftr-011, agf-studio-back ; profil partagé, et profil local dès que l'auxiliaire git y est livré (adr-083)

## Empêche

Deux conversations du même espace qui créent chacune le même ID dans leur clone et que git fusionne sans conflit ; une correction d'ID faite par l'agent seul et fusionnée sans que l'utilisateur l'ait vue ; un contrôle fait sur un arbre qui n'est pas celui qui entre dans `main`, ou exécuté par un processus qui tient un jeton ; une fusion bloquée pour toujours par une suppression ou un renommage d'artefact, par une erreur que la branche n'a pas causée, ou par une mise à jour d'agf-method sur `main`.

## Règle

Dans la séquence « OK » d'adr-084, après le rebase de la branche sur `origin/main` et la confirmation de l'utilisateur quand `main` a avancé, l'auxiliaire git exécute, sur ordre `check` du back end, `agf-method check` sur **le vault entier de l'arbre rebasé** et sur **le vault entier de l'arbre d'`origin/main`** (résultat gardé en cache par SHA de `main`), chacun dans un processus sans aucun jeton ni accès aux secrets, avec un délai propre de 60 s par arbre, à la version d'agf-method épinglée dans son image (adr-099, adr-083). Quand `agf-method/manifest.toml` de la branche rebasée déclare une autre version que celle de l'image, l'opération passe `bloquee` en le disant, et le back end recrée le pod par `resume` avec l'image étiquetée de cette version (adr-083) avant de rejouer la séquence. Le contrôle porte sur l'arbre exact qui sera avancé dans `main`. **Bloquent** la fusion les erreurs présentes dans le résultat de l'arbre rebasé et absentes de celui de `main`, comparées par (`rule`, `file`, `message`) sans la ligne ; les règles exclues de ce blocage sont nommées dans la configuration du back end (`ticket-cites-replaced-adr`, par exemple, qu'une branche qui remplace une ADR déclenche sur des tickets qu'elle ne touche pas) ; les autres erreurs et les avertissements sont montrés sans bloquer. Une erreur bloquante est dite à l'utilisateur dans la conversation ; la correction (renuméroter par `agf-method ids`, par exemple) est proposée par le super agent de la conversation sur la branche rebasée, relue et approuvée par l'utilisateur comme tout commit exact, poussée, puis le contrôle est rejoué ; ni le back end ni l'agent seul ne corrigent et fusionnent sans cette approbation.

Sur le poste, jusqu'à l'ADR qui portera l'auxiliaire sur Docker, la version locale continue de suivre la règle d'un ADR antérieur telle qu'écrite ; cet écart est tenu dans l'architecture.

## Pourquoi

un ADR antérieur faisait ramener `main` dans la branche puis corriger par l'agent seul avant un nouveau « OK » ; adr-084 rebase la branche et fait arbitrer chaque résolution par l'utilisateur, et le contrôle doit porter sur le résultat du rebase. La raison d'un ADR antérieur tient toujours : les scripts d'agf-method numérotent un nouvel artefact à partir du plus grand ID présent dans le dossier, donc deux clones obtiennent le même numéro, et git ne voit aucun conflit entre deux fichiers de noms différents [observé] (constat de la revue du 2026-10-20, un ADR antérieur). La revue indépendante du 2026-10-31 a mesuré que `agf-method check --paths` refuse un fichier absent (code de sortie 1), ce qui bloquait toute branche qui supprime ou renomme un artefact, et que le contrôle du vault entier prend une douzaine de secondes [mesure] : d'où le vault entier, un délai propre, et le blocage limité à ce que la branche a causé, parce qu'un vault qui porte déjà des erreurs ne doit pas interdire toute fusion ; une constatation de `check` porte `rule`, `file`, `line` et `message` mais aucun champ d'ID [observé] (exécution sur ce vault), d'où la différence entre deux arbres plutôt qu'une lecture des IDs dans les messages. Le contrôle tourne dans l'auxiliaire parce que le conteneur du CLI est à la main de l'agent, qui peut altérer son environnement, et sans jeton parce qu'il exécute du code de la méthode sur un arbre que l'agent a écrit.

Écartés : réserver les IDs dans le back end avant l'écriture, qui ferait du produit un second numéroteur à côté de la méthode (prd#d5) ; lancer le contrôle dans le conteneur du CLI ; bloquer sur toute erreur du vault.

## Depuis

2026-10-31

## Décidé par

Architect, sur les choix du product owner d'agf-studio du 2026-10-31
