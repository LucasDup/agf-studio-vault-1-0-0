---
id: adr-043
type: adr
title: "Les serveurs MCP intégrés du CLI tombent sous deux barrières : l'option du superviseur du pod et la vérification de SessionConfigFactory"
status: accepted
template_version: 1
kind: decision
supersedes: null
decided_by: Product owner d'agf-studio
accepted_on: 2026-11-25
---

# adr-043 · Les serveurs MCP intégrés du CLI tombent sous deux barrières : l'option du superviseur du pod et la vérification de SessionConfigFactory

## Porte sur

agf-studio-back (superviseur du CLI du pod, `SessionConfigFactory`) ; profil partagé sur EKS et profil local sur kind (adr-036) ; cap-super-agent ; adr-033, adr-034

## Empêche

Une seule barrière contre les serveurs MCP intégrés du CLI, placée là où elle ne peut pas agir : sur Kubernetes, le superviseur du pod lance le CLI et le SDK du back end se connecte à un CLI déjà lancé, sans prise sur sa ligne de commande. Un superviseur qui, faute de la configuration de sortie montée, se croit hors de Kubernetes et lance le CLI sans option, sans proxy ni autorité. Un serveur MCP chargé malgré l'option, qui ouvrirait à l'agent la lecture de GitHub hors de tout filtre.

## Règle

**Option.** Sur le profil partagé et sur le profil local sur kind, le superviseur du pod ajoute `--disable-builtin-mcps` à la ligne de commande du CLI qu'il lance. Il refuse de démarrer si `KUBERNETES_SERVICE_HOST` est présent et que la configuration de sortie n'est pas montée, et la garde d'adr-033 exige le volume de cette ConfigMap dans le gabarit de session.

**Vérification.** `SessionConfigFactory` déclare `github-mcp-server` parmi les serveurs désactivés de la session et, à chaque ouverture comme à chaque reprise (`resumeSession`), liste les serveurs MCP de la session et la refuse si l'un d'eux, quel qu'il soit, est chargé ou en chargement : la session ne déclare aucun serveur MCP, et un CLI relancé dans le même pod après une sortie à l'inactivité (adr-028) repasse la vérification.

### Ce que cet adr change dans `adr-034` et `adr-033`, qui restent `accepted` pour le reste

Selon architecture#d122 :

- `adr-033`, « La garde des Jobs est dans le code du back end », puce « Ce que les gabarits fixent » : « des volumes `emptyDir`, le seul secret du Job et la ConfigMap de sortie » : le volume de la ConfigMap de sortie est exigé dans le gabarit de session, non seulement permis.
- `adr-034`, « Serveurs MCP intégrés » : « `SessionConfigFactory` désactive les serveurs MCP intégrés du CLI par l'option `--disable-builtin-mcps` du CLI » devient les règles « Option » et « Vérification » ; la suite de ce paragraphe vaut telle qu'écrite.

## Pourquoi

Sur Kubernetes, le superviseur du pod lance le CLI, et le SDK s'y connecte [observé] (`agf-studio-back:container/continuity/supervisor.py`, branche `build/kind-m3-egress`, commit `395eda6`) : l'option vient du superviseur. Côté SDK (`com.github:copilot-sdk-java` 1.0.25), la session déclare ses serveurs désactivés et `mcp.list` rend l'état de chaque serveur [observé] (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/SessionConfigFactory.java`, même commit) : la vérification refuse une session qu'une option oubliée ou contournée aurait laissée ouverte.

Ce que les deux barrières ne bornent pas : un appel direct de l'agent, avec son jeton, au point de service de Copilot qui porte ces outils, à travers le proxy du CLI (adr-034, risque déjà nommé) ; l'essai SP-1 le tente depuis le shell de l'agent, et s'il aboutit, la question revient au product owner.

Alternative écartée : l'option seule, qu'une régression du superviseur ou du CLI lèverait sans que le back end le voie.

[déclaré] Product owner d'agf-studio, 2026-11-25.

## Depuis

2026-11-25

## Décidé par

Product owner d'agf-studio, sur proposition de l'Architect
