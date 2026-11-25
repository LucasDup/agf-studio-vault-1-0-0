---
id: adr-039
type: adr
title: "Exception pour le profil local : sur kind, le filtre seccomp commun d'adr-033 admet l'architecture native du poste, aarch64 sur un poste ARM, EKS restant en x86_64"
status: accepted
template_version: 1
kind: exception
supersedes: null
accepted_on: 2026-11-25
decided_by: Product owner d'agf-studio
review_before: 2027-02-24
---

# adr-039 · Exception pour le profil local : sur kind, le filtre seccomp commun d'adr-033 admet l'architecture native du poste, aarch64 sur un poste ARM, EKS restant en x86_64

## Porte sur

agf-studio-back (filtre seccomp commun du superviseur du CLI, de l'auxiliaire, du conteneur de sortie et du contrôle ; commande de démarrage du poste) ; profil local sur kind (adr-036) ; cap-super-agent ; adr-033, adr-034, adr-036, adr-040

## Empêche

Un confinement qui ne démarre pas sur kind, parce que le filtre d'adr-033 n'admet que x86_64 et que kind tourne en aarch64 sur les postes, ou un filtre propre au poste écrit à part. Un filtre qui reçoit l'architecture d'une entrée de configuration et la reçoit fausse : un filtre x86_64 sur un nœud aarch64 refuse tout appel et le processus meurt. Un filtre aarch64 qui arrive sur EKS par une image construite pour ARM.

## Règle

**L'architecture native.** À l'exécution, le filtre seccomp commun admet la seule architecture native du processus qui le pose, l'architecture d'audit de son ABI (`SCMP_ARCH_NATIVE` ou équivalent), jamais `uname -m` ni une entrée de configuration : x86_64 sur EKS, comme adr-033 le dit, aarch64 sur kind. Dans le test du filtre, l'architecture est un paramètre (adr-040). Tout appel d'une autre architecture est refusé (adr-040).

**aarch64 sur le seul poste.** L'architecture d'EKS tient à ses images, non à une garde du filtre : le pipeline des images d'EKS ne construit que `linux/amd64`, et une image amd64 sur un nœud ARM ne tournerait qu'en émulation, où aucun filtre ne se pose et le pod refuse de démarrer. Des nœuds ou des images ARM sur EKS demanderaient une nouvelle décision.

### Ce que cet adr change dans `adr-033`, qui reste `accepted` pour le reste

Selon architecture#d122 : dans « Le confinement, dans le pod », « l'architecture x86_64 seule, les numéros x32 refusés » vaut sur EKS et sur un poste x86_64 ; sur un poste ARM, le filtre de kind admet l'architecture aarch64 seule.

## Pourquoi

adr-036 fait tourner sur le poste le même Job de session et le même confinement que sur EKS, mais les postes et kind sont en aarch64 [mesure] (Docker Desktop, noyau `7.0.14-linuxkit`, processeur Apple, 2026-11-25) et adr-033 n'admet que x86_64 : sans cette exception, aucun conteneur confiné ne démarre sur kind et le confinement ne s'éprouve pas localement. Prendre l'architecture native évite une entrée qu'un poste x86_64 ou une image mal choisie rendrait fausse [mesure] (revue du 2026-11-25 : sur aarch64, un filtre x86_64 refuse chaque appel, le processus meurt).

Alternatives écartées : une règle générale, le filtre prenant l'architecture de l'image quel que soit le lieu, qui ouvrirait EKS à des nœuds ARM sans décision sur les images, le pipeline et la preuve de Landlock ; un poste en émulation x86_64, où aucun filtre ne se pose [mesure] (`prctl(PR_SET_SECCOMP)` répond `EINVAL` sous l'émulation amd64 de Docker Desktop, revue du 2026-11-25).

[déclaré] Product owner d'agf-studio, 2026-11-25 : l'exception limitée au profil local.

## Depuis

2026-11-25

## Décidé par

Product owner d'agf-studio, sur proposition de l'Architect

## Portée de l'exception

Écart à adr-033 (« Le confinement, dans le pod ») sur un point, pour le profil local seul : sur kind, sur un poste ARM, le filtre seccomp commun admet l'architecture aarch64, et non x86_64 seule ; sur un poste x86_64, adr-033 vaut sans changement. Sur EKS, rien ne change. Les précisions du filtre et de Landlock qui valent sur les deux lieux sont dans adr-040. Lu avec adr-036, qui fait reproduire EKS au poste, et adr-034, dont le conteneur de sortie pose le même filtre.

## Risque et parades

Risque : un confinement éprouvé sur aarch64 qui diffère de celui d'EKS (numéros d'appels, noyau, profil `RuntimeDefault`, ABI de Landlock), et un défaut qui ne se voit qu'en x86_64. Parades : une seule source pour le filtre, dont l'architecture est la seule différence, et son test rejoué pour chaque architecture (adr-040) ; Landlock au plancher de l'ABI 6 (adr-040) ; kind ne vaut pas preuve, et le préalable 3 d'adr-033 se prouve sur EKS en x86_64 avant le premier pod de session qu'y crée le back end (adr-033, adr-036).

Risque : du code 32 bits lancé dans le pod sur le poste. Le noyau du poste n'a pas `CONFIG_COMPAT` [mesure] : aucun appel AArch32 ne l'atteint ; un ELF 32 bits ne tourne que par une émulation en espace utilisateur dont les appels arrivent en aarch64, et le filtre et Landlock s'y appliquent. Risque : un filtre aarch64 sur EKS ; parades : le pipeline d'EKS ne construit que `linux/amd64`, et une image amd64 émulée sur ARM ne pose aucun filtre, donc refuse de démarrer [mesure].

## À revoir avant le

2027-02-24
