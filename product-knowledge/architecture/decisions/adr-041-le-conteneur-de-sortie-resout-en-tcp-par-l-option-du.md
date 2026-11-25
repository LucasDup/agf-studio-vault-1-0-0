---
id: adr-041
type: adr
title: "Le conteneur de sortie résout en TCP par l'option use-vc du pod et refuse, après résolution, les adresses de lien local et de métadonnées"
status: accepted
template_version: 1
kind: decision
supersedes: null
decided_by: Product owner d'agf-studio
accepted_on: 2026-11-25
---

# adr-041 · Le conteneur de sortie résout en TCP par l'option use-vc du pod et refuse, après résolution, les adresses de lien local et de métadonnées

## Porte sur

agf-studio-back (gabarit du Job de session et sa garde, point d'entrée `egress` et son test) ; profil partagé sur EKS et profil local sur kind (adr-036) ; cap-super-agent ; adr-033, adr-034, adr-040

## Empêche

Un conteneur de sortie qui résout par UDP, ce que le filtre d'adr-040 refuse, et qui ne joint plus rien une fois confiné ; deux moyens de passer en TCP, l'un dans le gabarit, l'autre dans le proxy. Un nom admis ou un tunnel dont la résolution mène à un point de métadonnées ou d'identité du nœud.

## Règle

**Résolution en TCP par le pod.** Le gabarit du Job de session pose `dnsPolicy: ClusterFirst` et `dnsConfig.options` égal à `[{name: use-vc}]` exactement dans la spécification du pod, et la garde d'adr-033 le vérifie comme le reste du gabarit ; Kubernetes l'écrit dans le `resolv.conf` de chaque conteneur. Le conteneur de sortie résout par le résolveur de la glibc, sans client DNS propre ni variable `RES_OPTIONS`. Les autres conteneurs du pod ne résolvent rien eux-mêmes : ils passent des noms au proxy.

**Adresses résolues.** Le proxy vérifie le nom avant toute résolution (adr-033), le résout une seule fois, et ne se connecte qu'à une adresse ainsi vérifiée, jamais par le nom. En défense en profondeur, pour un nom de liste comme pour un tunnel, il ramène toute adresse IPv6 mappée sur IPv4 (`::ffff:0:0/96`) à sa forme IPv4, puis refuse le tunnel si l'une des adresses rendues tombe dans ces plages : `169.254.0.0/16`, `fe80::/10`, `::ffff:169.254.0.0/112` et `fd00:ec2::/64` (service de métadonnées et agent d'identité des pods d'EKS), `127.0.0.0/8`, `::1`, `0.0.0.0/8` et `::` (boucle locale et adresse non spécifiée, qui mèneraient aux ports des autres conteneurs du pod). Le refus est journalisé ; toute autre adresse est admise, privée comprise. Le test du proxy vérifie chaque plage, une adresse mappée sur IPv4 de chacune, une réponse qui mêle une adresse refusée et une adresse admise, et l'absence de seconde résolution.

### Ce que cet adr change dans `adr-033`, qui reste `accepted` pour le reste

Selon architecture#d122 :

- `adr-033`, « Le confinement, dans le pod », puce « Le proxy de sortie » : « sa résolution passant en TCP (`options use-vc`) » se fait par l'option du pod de la règle « Résolution en TCP par le pod », et le proxy applique la règle « Adresses résolues ».
- `adr-033`, « La garde des Jobs est dans le code du back end », puce « Ce que les gabarits fixent » : la liste compte aussi `dnsPolicy: ClusterFirst` et `dnsConfig.options` égal à `[{name: use-vc}]` du pod de session.

## Pourquoi

Le filtre d'adr-040 refuse l'UDP ; le conteneur de sortie construit au jalon 3 résout par le résolveur du système, donc en UDP [observé] (`agf-studio-back:container/auxiliary/egress.py`, branche `build/kind-m3-egress`, commit `395eda6`), et ne joindrait plus rien sous le confinement. `options use-vc` est l'option qu'adr-033 nomme ; le pod la reçoit de Kubernetes sans code, la garde la vérifie, et la glibc de l'image (Debian bookworm) la lit.

Les deux règles fixent une seule chose, le chemin par lequel le proxy obtient et emploie une adresse : une résolution, en TCP, vérifiée, à laquelle seule il se connecte. Le service de métadonnées écoute sur le port 80, que Landlock ferme déjà au conteneur de sortie (443, 53 et ports des tunnels, adr-033) : le refus des adresses est une défense en profondeur, pour un port de tunnel qui viendrait à les servir. [document] docs.aws.amazon.com : le service de métadonnées répond aussi en `[fd00:ec2::254]`, l'agent d'identité des pods d'EKS en `169.254.170.23` et `[fd00:ec2::23]`. Les noms admis appartiennent à des zones que tiennent GitHub ou la banque ; un filtre « adresses publiques » couperait le GitLab de l'entreprise, qui résout en adresse privée. [mesure] Revue du 2026-11-25 : sur kind, `dnsConfig.options use-vc` arrive dans le `resolv.conf` de chaque conteneur et le DNS du cluster répond en TCP ; dans l'image de l'auxiliaire (glibc 2.36), sous un filtre qui refuse l'UDP par l'errno 131, la résolution échoue sans `use-vc` et aboutit avec.

Alternatives écartées : une variable `RES_OPTIONS` du seul conteneur de sortie, à ajouter à la liste fixe des variables d'adr-033 ; un client DNS en TCP dans le proxy, plus de code ; un filtre des adresses privées.

[déclaré] Product owner d'agf-studio, 2026-11-25.

## Depuis

2026-11-25

## Décidé par

Product owner d'agf-studio, sur proposition de l'Architect
