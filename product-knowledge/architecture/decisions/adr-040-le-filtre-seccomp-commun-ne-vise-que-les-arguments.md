---
id: adr-040
type: adr
title: "Le filtre seccomp commun ne vise que les arguments réseau, refuse par un errno propre, et Landlock n'emploie que l'ABI 6, sur kind comme sur EKS"
status: accepted
template_version: 1
kind: decision
supersedes: null
decided_by: Product owner d'agf-studio
accepted_on: 2026-11-25
---

# adr-040 · Le filtre seccomp commun ne vise que les arguments réseau, refuse par un errno propre, et Landlock n'emploie que l'ABI 6, sur kind comme sur EKS

## Porte sur

agf-studio-back (filtre seccomp commun, règles Landlock et auto-tests du superviseur du CLI, de l'auxiliaire, du conteneur de sortie, du contrôle et de son conteneur d'initialisation ; test du filtre) ; profil partagé sur EKS et profil local sur kind (adr-036) ; cap-super-agent ; adr-033, adr-034, adr-036, adr-039

## Empêche

Deux lectures du filtre « en liste d'autorisation » d'adr-033 : l'une qui ne filtre que les arguments réseau, l'autre qui dresse la liste complète des appels système, à tenir par architecture. Un auto-test qui réussit sans le filtre parce que le noyau ou le profil du runtime refusent déjà l'appel (MPTCP absent du noyau, `io_uring_setup` refusé par `RuntimeDefault`, x32 désactivé), et un confinement régressé qui passe pour sain. Un drapeau ou un droit Landlock d'une ABI que le poste a et qu'EKS n'a pas, qui passe sur kind et échoue ou se replie sur EKS. Un filtre et son test qui traduisent les numéros d'appels par deux moyens différents.

## Règle

**Ce que vise le filtre.** Le filtre seccomp commun laisse passer tout appel système qu'il ne vise pas ; la base des appels reste le profil `RuntimeDefault` que posent les gabarits (adr-033). Il ne vise que : l'architecture admise et, sur x86_64, les numéros portant `__X32_SYSCALL_BIT` ; `socket` et `socketpair`, permis pour les seules familles, types et protocoles qu'adr-033 liste (pour le conteneur de contrôle, `AF_UNIX` seul) et refusés pour tout autre ; les refus nommés d'adr-033 (`MSG_FASTOPEN` par `sendto`, `sendmsg` et `sendmmsg`, `TCP_FASTOPEN_CONNECT` et `TCP_ULP` par `setsockopt`, `io_uring_setup`). Chaque argument de type `int` (famille, type, protocole, niveau, nom d'option, drapeaux) se compare sur ses 32 bits bas, le noyau ignorant les 32 bits hauts. Il ne tient aucune liste complète d'appels système ; ses règles sont les mêmes sur toute architecture admise.

**Un errno propre.** Le filtre refuse par `ENOTRECOVERABLE` (131 sur x86_64 et aarch64), constante de la source commune : le noyau ne la rend pour aucun des appels que vise le filtre, et aucun runtime du pod ne la réessaie. Chaque tentative d'un auto-test vise le mécanisme qui la borne dans son domaine et n'est réussie que si elle échoue par lui : par cet errno quand le filtre la vise, par `EACCES` pour une connexion ou une lecture que borne Landlock, par `EPERM` pour un signal hors de sa portée. Tout autre échec, comme toute tentative qui aboutit, fait refuser le démarrage. Un domaine ne tente que ce que son propre confinement borne :

| Domaine | Refusé par le filtre (131) | Refusé par Landlock |
|---|---|---|
| Agent (CLI et ce qu'il lance) | socket UDP, MPTCP, SCTP ; envoi `MSG_FASTOPEN` ; appel x32 sur x86_64 | service de métadonnées, API de Kubernetes, lecture du montage du secret (`EACCES`) ; signal au superviseur (`EPERM`) ; sur kind, les cibles d'adr-036 |
| Auxiliaire | socket UDP, MPTCP, SCTP ; envoi `MSG_FASTOPEN` ; appel x32 sur x86_64 | service de métadonnées, API de Kubernetes ; sur kind, les cibles d'adr-036 (`EACCES`) |
| Conteneur de sortie | socket UDP, MPTCP, SCTP ; envoi `MSG_FASTOPEN` ; appel x32 sur x86_64 | service de métadonnées (`EACCES`) ; ni l'API de Kubernetes ni les cibles d'adr-036, que son port 443 ne borne pas |
| Conteneur d'initialisation du contrôle | socket UDP, MPTCP, SCTP ; envoi `MSG_FASTOPEN` ; appel x32 sur x86_64 | service de métadonnées (`EACCES`) |
| Conteneur de contrôle | socket IP ; appel x32 sur x86_64 | aucun Landlock (adr-033) |

**Une source, un outil.** Le filtre et son test sont produits par la même source et le même outil de compilation, nommé avec sa version dans cette source et épinglé à la même version dans l'image et dans la CI ; à l'exécution, l'architecture est celle du processus (adr-039) ; dans le test, un paramètre. Le test du filtre rejoue le programme BPF sur des `seccomp_data` fabriqués, pour chaque architecture admise : il vérifie l'ensemble exact des règles ci-dessus, y compris des arguments dont les 32 bits hauts sont à 1, l'errno rendu, le refus de toute autre architecture (`AUDIT_ARCH_I386`, `AUDIT_ARCH_ARM`, et l'autre architecture 64 bits) et, sur x86_64, le refus de `__X32_SYSCALL_BIT`. À l'exécution, aucun auto-test n'émet un appel d'une architecture que le processeur n'exécute pas.

**Landlock au plancher.** Le nœud offre l'ABI 6 ou plus ; les règles et les drapeaux de `landlock_create_ruleset` et `landlock_restrict_self` n'emploient que ce que définit l'ABI 6 : ni `LANDLOCK_RESTRICT_SELF_LOG_*` (ABI 7), ni `LANDLOCK_RESTRICT_SELF_TSYNC` (ABI 8), ni aucun droit d'une ABI plus récente, sans repli. Employer davantage demande une nouvelle décision.

### Ce que cet adr change dans `adr-033` et `adr-036`, qui restent `accepted` pour le reste

Selon architecture#d122, dans adr-033, « Le confinement, dans le pod » :

- « **Le filtre seccomp commun**, en liste d'autorisation, que chaque conteneur confiné pose sur lui-même » se lit selon la règle « Ce que vise le filtre » ci-dessus.
- « une règle Landlock, ABI 6 ou plus, sans repli » (le domaine de l'agent) et « Landlock, ABI 6 ou plus » (le domaine de l'auxiliaire) se lisent avec la règle « Landlock au plancher ».
- « si une tentative aboutit, il refuse de démarrer » (le domaine de l'agent), et chaque « son auto-test » du domaine de l'auxiliaire, du conteneur de sortie, du conteneur de contrôle et de son conteneur d'initialisation, se lisent avec la règle « Un errno propre », qui ajoute l'appel x32 sur x86_64.

Dans adr-036, « Pas de NetworkPolicy sur kind » : « un pod de session ne joint ni l'API du cluster (6443), ni un nœud kind (kubelet 10250, NodePort), ni l'hôte (`host.docker.internal`) » et « L'auto-test d'adr-033 le vérifie sur kind, étendu à ces cibles » valent pour l'agent, l'auxiliaire et le contrôle ; le conteneur de sortie, qui joint le port 443 de tout hôte pour ses tunnels, joint l'API du cluster sur 443 sans jeton, et son auto-test ne vise pas ces cibles (tableau de la règle « Un errno propre »).

## Pourquoi

Le filtre d'adr-033 vise les arguments réseau, non la liste des appels : il refuse `io_uring_setup` nommément, ce qui serait inutile sous une liste complète. Lu ainsi, il se porte d'une architecture à l'autre sans liste à tenir par architecture pour Node, Python, git et le proxy [déclaré] (product owner d'agf-studio, 2026-11-25).

[mesure] Revue du 2026-11-25 dans des conteneurs jetables du poste (Docker Desktop, noyau `7.0.14-linuxkit`, aarch64) : `CONFIG_MPTCP` absent, si bien qu'une socket MPTCP échoue sans filtre ; `io_uring_setup` répond `EPERM` sous le profil par défaut de Docker ; un filtre sur le type de socket refuse UDP et laisse TCP ; Landlock répond l'ABI 8. [document] docs.kernel.org, « Landlock », lu le 2026-11-25 : l'ABI 6 apporte la portée des signaux et des sockets abstraites, l'ABI 7 les seuls drapeaux de journal, l'ABI 8 le seul drapeau `TSYNC` ; man `seccomp(2)` : x32 partage `AUDIT_ARCH_X86_64` et se refuse par `__X32_SYSCALL_BIT`, et un filtre ne lit que des arguments scalaires (le niveau et le nom d'option de `setsockopt`, les drapeaux d'envoi le sont). EKS répond l'ABI 7 (adr-033).

[document] man `seccomp(2)` et `kernel/seccomp.c` (Linux 6.18) : `SECCOMP_RET_ERRNO` rend toute valeur jusqu'à 4095 ; entre deux filtres l'action la plus restrictive l'emporte et, à action égale, celle du filtre posé en dernier, le nôtre, avec son errno. Si `RuntimeDefault` tue ou piège un appel visé, l'auto-test échoue et le démarrage est refusé, ce qui est voulu. `ENOTRECOVERABLE` est l'errno des mutex robustes [hypothèse] : son innocuité pour Node, Python, git et le proxy se confirme au jalon du confinement, sur kind puis à l'essai SP-1.

Conséquence acceptée : le conteneur de sortie, qui joint le port 443 de tout hôte pour ses tunnels, joint aussi l'API de Kubernetes sur 443, sans jeton (401), sur kind comme sur EKS (adr-033) ; son auto-test ne la vise donc pas.

Alternatives écartées : une liste complète d'appels système par architecture, coûteuse à tenir et à éprouver ; des auto-tests qui tiennent tout échec pour un succès, qui passent sur un noyau sans MPTCP ou sous un `RuntimeDefault` plus strict même si le filtre a régressé ; un plancher fixé sur les seuls droits, qu'un drapeau d'ABI 7 ou 8 contournerait.

## Depuis

2026-11-25

## Décidé par

Product owner d'agf-studio, sur proposition de l'Architect
