# Historique : architecture

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

Origine : architecture · kept · - · - · r1
- **d1** · 2026-10-21 · agf-studio-back:ci/contract fusionne les fichiers de contrat complets par paths et components.schemas seulement : un schéma partagé (Problem) doit être identique dans chaque fichier, et aucun components.parameters ne survit [observé]. Le chemin agf-studio-back:contracts/openapi.yaml est prévu par ce script [observé]. ck:2-architecture#2-3-conception-d-api-rest@a02aa42 : 503 avec Retry-After, erreur avec code, reference, message [document].
  - Raison : retenu du session log
  - Décidé par : session

Origine : architecture · kept · - · - · r1
- **d2** · 2026-10-21 · conversations.yaml repris : abandon et reprise par PATCH (ftr-002#d11), « OK » asynchrone sur une révision relue par POST merges, nouveau « OK » après conflit résolu (ftr-002#d10), cause typée des erreurs de session (sty-021#c1), schéma Problem partagé (adr-004), aucun verbe dans les chemins (ck:2-architecture#2-3@a02aa42). Questions ftr-002#q8 et #q9, q6 abandonnée.
  - Raison : retenu du session log
  - Décidé par : session

Origine : architecture · kept · - · - · r1
- **d4** · 2026-10-22 · [hypothèse] connexions, repositories-lies et demarrage se déduisent de leurs faits ; inbox et configuration se déclarent par PATCH ; tout membre peut sauter ; la progression compte tout statut sur la branche principale et répond 503 si le vault ne se lit pas. Dépend de ftr-004#q2, q3, q5, q6 (product owner, UX).
  - Raison : retenu du session log
  - Décidé par : session

Origine : architecture · kept · 2026-10-31 · - · r1
- **d53** · 2026-10-31 · Cible confirmée par le product owner [déclaré] (2026-10-31) : back end sur Kubernetes (EKS), mémoire persistée dans MongoDB, front sur CloudFront, runtime = images Docker sur EKS avec Copilot CLI et le harnais agf-method injecté, crédits Copilot de l'utilisateur par sa connexion GitHub, GitLab par jetons : lecture sur les repositories cibles, écriture sur le seul repository du vault. La version locale (adr-009) est une étape, pas la cible. Logique à challenger : un clone du vault par espace monté et partagé entre les utilisateurs de l'espace ; une branche feat/{conv-slug} par conversation ; commits validés régulièrement par l'utilisateur sur sa branche, push à la validation finale ; conflit résolu avec l'utilisateur.
  - Raison : retenu du session log
  - Décidé par : product owner d'agf-studio

Origine : architecture · kept · 2026-10-31 · - · r1
- **d54** · 2026-10-31 · Accord du product owner [déclaré] (2026-10-31) : le clone est coupé en deux. Un clone de lecture de main par espace chez le back end (adr-023, relu toutes les 30 s, sert l'interface) ; un clone frais du vault par conversation dans le conteneur de session, fait depuis GitLab au démarrage avec le jeton de lecture, sur sa branche poussée après chaque commit approuvé. Aucun volume partagé entre le back end et les sessions ; GitLab est la seule vérité. Remplace la lecture d'adr-024 « le seul worktree de sa conversation » comme worktree d'un clone de l'espace.
  - Raison : retenu du session log
  - Décidé par : product owner d'agf-studio

Origine : architecture · kept · 2026-10-31 · - · r1
- **d55** · 2026-10-31 · Accord du product owner [déclaré] (2026-10-31) : option A. Le pod de session d'une conversation a deux conteneurs sur un volume éphémère commun : le Copilot CLI (jeton GitHub et token Neurones de l'utilisateur, par l'entrée standard) et un auxiliaire git qui porte seul le jeton GitLab et exécute clone, fetch, commit, push sur ordre du back end par une API interne du pod ; aucun espace de processus partagé. Vérifié [document] : Kubernetes ne partage pas l'espace de processus entre conteneurs d'un pod sans shareProcessNamespace ; GitLab protège une branche par motif, restreint push/merge et bloque le push forcé. À écrire : la règle est portée par adr-024 (pod de session et clones), la règle est portée par adr-024 (cycle git de la conversation) ; la version locale garde le montage Docker jusqu'à l'auxiliaire : ligne d'Écarts.
  - Raison : retenu du session log
  - Décidé par : product owner d'agf-studio

Origine : architecture · replaced · 2026-11-01 · product owner d'agf-studio · r1
- **d88** · 2026-11-01 · Le product owner confirme les décisions actuelles sur les clones : le back end ne garde que le clone de lecture du vault par espace, le code des repositories liés est cloné par l'auxiliaire git à la création de chaque pod de session (adr-024, adr-025, adr-023, architecture#d59). req-066 est donc à réécrire pour ne pas supposer de clone de code dans le back end.
  - Raison : Réponse du product owner [déclaré] (2026-11-01) : « Les décisions me semblent bien ». Il demande de voir comment gérer le côté éphémère des pods Kubernetes (question ouverte ci-contre).
  - Décidé par : product owner d'agf-studio
  - Remplacée par : architecture#d89

Origine : architecture · replaced · 2026-11-03 · exécution headless · r1
- **d102** · 2026-11-03 · [déclaré] L'étape 5 de la fusion d'adr-024 se lit désormais : « annonce fusionnée, CLOSE des deux refs par l'auxiliaire, puis suppression du pod ». Le back end avance le clone de lecture de l'espace en avance rapide (adr-023), annonce fusionnee, puis l'auxiliaire du pod exécute CLOSE sur les deux refs agf-studio/conv-{id}-{slug} et agf-studio/wip/conv-{id} avec gardes SHA, et le pod de session n'est supprimé qu'ensuite ; le nettoyage n'est completed que quand l'absence des deux refs et de chaque reste du pod est prouvée (sty-104#d10). adr-024 est accepté et n'est pas édité : cette décision le complète sur ce seul point, et les stories qui citent son étape 5 (sty-104, sty-122) se lisent avec elle. Aucun nouvel adr n'est ouvert.
  - Raison : [déclaré] Direction donnée par l'orchestrateur, sur la délégation du product owner du 2026-11-03, exécutée sans humain dans la boucle : l'architecte n'a pas décidé et aucun rôle n'a participé à cette décision. [document] Le pod de session tient seul le jeton d'écriture et exécute les opérations de l'auxiliaire (adr-024, adr-025) : supprimer le pod avant CLOSE, comme l'écrivait l'étape 5 (« supprime le pod de session et les branches »), ne laisserait personne pour supprimer les refs. La méthode ne modifie pas un adr accepté (agf-method/ adr « never edited once accepted ») et un nouvel adr n'est pas demandé : la décision d'architecture porte l'amendement. [hypothèse] L'ordre d'adr-024 « le pod, puis les branches » repris par sty-104#d7 est remplacé par cet ordre ; l'auxiliaire est encore joignable à l'étape de CLOSE parce que le pod est vivant.
  - Décidé par : exécution headless
  - Remplacée par : architecture#d103

Origine : architecture · replaced · 2026-11-03 · reviewer · r1
- **d104** · 2026-11-03 · adr-028 : accepté — revue indépendante de l'adr, rôle reviewer, exécution headless. Verdict global : bon. Lentille de vérification : l'adr nomme aucune technologie ni version ; la seule règle nouvelle (CLOSE des deux refs par l'auxiliaire du pod, puis suppression du pod, nettoyage completed seulement après l'absence prouvée des deux refs puis des restes du pod) est celle que le code de la branche sty-104-back tient (RuntimeClosure.close : pod.cleanup après CLOSE completed, cleanup unknown sinon) et que sty-104#c7 vérifie par un autre que le constructeur. Lentille adverse : deux unités qui suivent adr-028 à la lettre ne se contredisent pas sur l'ordre ; le trou qui reste (le back end meurt avant CLOSE, pod supprimé au démarrage, refs conservées, nettoyage unknown) est dit par l'adr, tenu par la ligne d'Écarts et porté par sty-122 (brouillon, question q1 à l'architecte) ; l'abandon n'est pas touché (pod conservé, sty-104#d10 b). Fidélité : adr-028 reprend adr-024 mot pour mot (diff relu), hors le titre, supersedes, l'étape 5, un paragraphe de justification, la date et le crédit.
  - Raison : Revue indépendante de l'adr-028 seul, avec ARCHITECTURE.md et les adr accepted en contexte. Le diff avec adr-024 ne montre que le titre, le statut, supersedes, l'étape 5, un paragraphe ajouté, la date et la ligne de crédit. Tickets signalés par transition set adr-028 accepted --check-only : sty-028, 102, 104, 106, 107, 109, 111, 112, 117, 118, 119, 121 et 122. Je n'ai relevé aucun critère de sty-028, 102, 106, 107, 109, 111, 112, 117, 118, 119 ni 121 qui parle de la suppression du pod, de l'ordre des refs ou de l'étape 5 (recherche dans leur texte) : un changement limité à l'ordre de l'étape 5 ne les touche pas, ils ne citent adr-024 que pour d'autres règles. Dépendent de l'ancien ordre : sty-104 (c7 et d10, déjà écrits dans le nouvel ordre ; leurs références devraient citer adr-028) et sty-122 (limite de l'ordre). sty-101 (done, fusion) n'est pas signalé et ne porte aucun critère sur ce point. Reste un effet de bord, non bloquant : les tickets et adr qui citent adr-024 le liront superseded, sans que leur sens change.
  - Décidé par : reviewer
  - Remplacée par : architecture#d106

Origine : architecture · replaced · 2026-11-11 · product owner d'agf-studio · r1
- **d121** · 2026-11-11 · [hypothèse] La convention de texte tient pour adr-031 : il cite les phrases d'adr-015 et d'adr-016 qu'il change et les deux restent `accepted` (précédent architecture#d65). L'écart est déposé comme écart de la méthode par la coordination.
  - Raison : Réponse de la coordination à architecture#q50.
  - Décidé par : coordination
  - Remplacée par : architecture#d122

Origine : architecture · corrected · 2026-11-19 · Architect · r1
- **d129** · 2026-11-19 · Porte du relecteur sur adr-032 (pods de session et de contrôle en Jobs sur EKS, arbres du contrôle servis par l'auxiliaire, proxy de sortie du namespace sous des NetworkPolicy posées par Flux, garde Kyverno des Jobs et des secrets du back end, jeton du port du CLI et TLS vers le pod) : acceptée après corrections. Cinq tours de revues indépendantes en contexte neuf le 2026-11-19 (liste de contrôle, vérification, contradiction et sécurité) : passable aux quatre premiers, chaque constat corrigé en place ; le cinquième a clos les sept points du quatrième et demandé de borner les secrets créés par le back end (type `kubernetes.io/service-account-token`), corrigé ensuite (commit 22a75c3). Les 18 phrases citées d'adr-028, adr-025 et adr-030 sont vérifiées mot pour mot par script ; lint_adr et agf-method check sans constat. Le déploiement reste suspendu à architecture#q51 et architecture#q52.
  - Raison : Verdicts des relecteurs du 2026-11-19 ; choix du product owner d'agf-studio du même jour (Job de contrôle, proxy, jeton et TLS, arbres servis par l'auxiliaire, un seul adr, Job du pod de session, risque du namespace partagé pour le POC).
  - Décidé par : Architect

Origine : architecture · corrected · 2026-11-24 · Architect · r1
- **d131** · 2026-11-24 · q51 et q52 : non. Le compte de service `admin` de `agf`, sous lequel tournent toutes les Kustomizations de Flux, ne peut poser ni NetworkPolicy (`networking.k8s.io`, Calico, `ApplicationNetworkPolicy` d'AWS) ni Policy Kyverno d'aucune sorte (`Policy`, `NamespacedValidatingPolicy`, `PolicyException`) ; son Role `admin` est généré et protégé par la plateforme (`auto-ns-rolebinding-admin`), qui pose elle-même les NetworkPolicy du namespace (`auto-ns-networkpolicy-*`). L'application par le CNI n'est donc pas à prouver pour agf-studio. Les préalables d'adr-032 tombent ; adr-033 (exception du POC) les remplace.
  - Raison : [observé] 2026-11-24, eks-nprd-dev : `kubectl auth can-i create <ressource> -n agf --as=system:serviceaccount:agf:admin` répond no pour chacune de ces ressources et yes pour `ingresses` et `jobs` ; Role `admin` lu (labels `generate.kyverno.io/policy-name: auto-ns-role-admin`, `protected: "true"`). [déclaré] product owner d'agf-studio, 2026-11-24 : pas de droits de plus, et la plateforme ne posera pas les politiques d'agf-studio.
  - Décidé par : Architect

Origine : architecture · corrected · 2026-11-24 · Architect · r1
- **d132** · 2026-11-24 · Porte du relecteur sur adr-033 (exception du POC sur EKS : ni NetworkPolicy ni Policy Kyverno d'agf-studio ; l'agent et l'auxiliaire confinés dans le pod par Landlock et un filtre seccomp en liste d'autorisation, derrière un proxy du pod à deux listes de noms ; le contrôle sans réseau ; la garde des Jobs et des secrets dans le code du back end ; les preuves de chaque port ; trois preuves avant le premier pod de session créé par le back end) : acceptée après corrections. Quatre tours de revues indépendantes en contexte neuf le 2026-11-24 (liste de contrôle, vérification, contradiction et sécurité) : passable au premier tour (préalable sans les preuves des ports, voisins non mesurés, droits de Flux non mesurés, req-031) ; passable et faible au deuxième (MPTCP et SCTP hors de Landlock, port du proxy ouvert vers tout hôte, ABI des portées, secrets lisibles par l'agent) ; passable et faible au troisième (TCP Fast Open, conteneurs de sortie et d'initialisation sous Landlock seul) ; bon au quatrième, sans constat critique ni élevé, ses deux constats moyens (plage réservée dans les ports éphémères, io_uring du contrôle) corrigés comme il le prescrivait (commit suivant 8a5043d), sans nouveau tour. Les 19 phrases citées d'adr-032 et d'adr-028 sont vérifiées mot pour mot par script ; lint_adr et agf-method check sans constat. Le contournement de Landlock par MPTCP et sa fermeture par le filtre seccomp sont mesurés sur EKS.
  - Raison : Verdicts des relecteurs du 2026-11-24 ; mesures du même jour dans le namespace agf (droits, admission à blanc, sondes réseau et de confinement) ; choix du product owner d'agf-studio du même jour (pas de droits de plus, confinement dans le pod, auxiliaire vers le seul GitLab, aucune destination GitHub hors de Copilot, plage réservée, listes de sortie dans agf-iac-flux-apps, garde dans le code, essai SP-1 avec un compte d'essai).
  - Décidé par : Architect

Origine : architecture · kept · 2026-11-24 · - · r1
- **d134** · 2026-11-24 · [observé] 2026-11-24, eks-nprd-dev, namespace agf : toutes les Kustomizations Flux tournent sous le compte de service agf:admin, lié au Role admin généré et protégé par Kyverno (auto-ns-rolebinding-admin). kubectl auth can-i --as=system:serviceaccount:agf:admin répond no pour networkpolicies (networking.k8s.io, crd.projectcalico.org, networking.k8s.aws applicationnetworkpolicies) et pour toute Policy Kyverno (policies.kyverno.io, namespacedvalidatingpolicies, policyexceptions). q51 et q52 : non. La plateforme pose elle-même les NetworkPolicy du namespace (auto-ns-networkpolicy-self, -monitoring, -default-deny-ingress, -allow-ingress-public/internal, README d'agf-iac-flux-cluster).
  - Raison : retenu du session log
  - Décidé par : Architect

Origine : architecture · kept · 2026-11-24 · - · r1
- **d135** · 2026-11-24 · [observé] 2026-11-24, admission par dry-run serveur dans agf : refusés hostPath (disallow-host-path), hostNetwork (disallow-host-namespaces), privilège et escalade (disallow-privilege-escalation), runAsUser 0 (require-run-as-non-root-user), sans drop ALL ni seccomp (disallow-capabilities-strict, restrict-seccomp-strict), sans requests/limits (require-requests-limits) ; admis : un Job sous serviceAccountName admin avec jeton monté, un Job sous temporal-workers, un secret kubernetes.io/service-account-token annoté pour admin ; un Job sans sondes est admis.
  - Raison : retenu du session log
  - Décidé par : Architect

Origine : architecture · kept · 2026-11-24 · - · r1
- **d136** · 2026-11-24 · [observé] 2026-11-24, sonde réseau (Job de agf, sans jeton, image indexer signée) : IMDS 169.254.169.254 TCP ouvert, PUT du jeton IMDSv2 sans réponse (4 s), GET v1 401 ; API Kubernetes joignable, 401 en anonyme ; services de agf joignables (broker de jetons, fyl-backend, MCP, temporal-frontend 7233, temporal-web) ; sortie : github.com, api.github.com, raw.githubusercontent.com, gist.github.com, gitlab.laforge, gitlab.com (403), pypi.org, registry.npmjs.org, s3.eu-west-3, sts, google.com répondent ; example.org et pastebin.com : poignée TLS sans réponse ; neurones : autorité interne.
  - Raison : retenu du session log
  - Décidé par : Architect

Origine : architecture · kept · 2026-11-24 · - · r1
- **d137** · 2026-11-24 · [déclaré] 2026-11-24 : pas plus de droits que ceux d'aujourd'hui dans agf ; la plateforme ne posera pas nos politiques. Choix : un adr qui amende adr-032 par citation (d122) ; plus de proxy de sortie, le filtre amont de l'entreprise ; l'entrée du pod tenue par jeton, TLS épinglé, signature et tickets ; le Job de contrôle garde le réseau ; la garde des Jobs passe dans le code du back end, risque accepté pour le POC (un back end compromis vaut une personne d'AGF dans agf), lanceur séparé reporté avec le namespace propre ; q51 et q52 répondues par cet adr ; préalable remplacé par la sonde.
  - Raison : retenu du session log
  - Décidé par : product owner d'agf-studio

Origine : architecture · kept · 2026-11-24 · - · r1
- **d138** · 2026-11-24 · [observé] 2026-11-24 : kubectl auth can-i --as=system:serviceaccount:agf:admin répond yes pour create roles, rolebindings, serviceaccounts, secrets, et create/get/list/watch/delete jobs, get/list/watch pods, get pods/log ; no pour bind et escalate. Essai à blanc serveur, sous admin : ServiceAccount et Role agf-studio-backend (jobs create/get/list/watch/delete, secrets create, pods get/list/watch, pods/log get) admis ; RoleBinding admis vers un Role existant. Serveur Kubernetes v1.37.1-eks-91f89a9. Webhook de validation de Kyverno nommé validate.kyverno.svc-ignore ; sa failurePolicy et la version de Kyverno ne sont pas lisibles (forbidden).
  - Raison : retenu du session log
  - Décidé par : Architect

Origine : architecture · kept · 2026-11-24 · - · r1
- **d139** · 2026-11-24 · [observé] 2026-11-24, appels sans identité par port-forward : temporal-frontend:7233 répond sans authentification (temporal operator namespace list : temporal-system, default, indexer, cyber ; temporal workflow list --namespace cyber liste les RemediationCveWorkflow) ; temporal-web /api/v1/namespaces 401 ; broker de jetons /api/tokens 401, /actuator/health 200 ; fyl-backend /api/v1/projects 401, /actuator/env 401, /actuator/health 200 ; retrodoc-knowledge-graph-mcp : chemins non trouvés (404), non déterminé. Aucun signal ni démarrage de workflow tenté.
  - Raison : retenu du session log
  - Décidé par : Architect

Origine : architecture · kept · 2026-11-24 · - · r1
- **d140** · 2026-11-24 · [déclaré] 2026-11-24 : pour l'essai SP-1 sur EKS, le pod de session du kit tourne avec le port du CLI sans jeton ni TLS, le temps d'un essai court, avec un compte GitHub d'essai, le Job supprimé aussitôt après.
  - Raison : retenu du session log
  - Décidé par : product owner d'agf-studio

Origine : architecture · kept · 2026-11-24 · - · r1
- **d141** · 2026-11-24 · [observé] 2026-11-24, sonde de confinement (Job de agf, uid 10001, CapEff 0, NoNewPrivs 1, seccomp RuntimeDefault, image indexer signée) sur le nœud ip-172-19-72-83 : Bottlerocket, noyau 6.18.56, x86_64, Landlock ABI 7. Sans confinement, temporal-frontend:7233, IMDS 80, API 443, github 443, fyl-backend 80 s'ouvrent. Sous une règle Landlock (connect TCP permis vers le seul port 18888), le port 18888 local s'ouvre, tous les autres répondent EACCES, y compris depuis un processus petit-enfant ; la résolution DNS par UDP passe encore. Sous un filtre seccomp posé par le processus (socket AF_INET/AF_INET6 → EPERM), plus aucune connexion IP ni résolution DNS, socket AF_UNIX permis, petit-enfant compris. Aucun droit ni capacité n'a été demandé.
  - Raison : retenu du session log
  - Décidé par : Architect

Origine : architecture · kept · 2026-11-24 · - · r1
- **d142** · 2026-11-24 · [déclaré] 2026-11-24 : confinement de l'agent dans le pod (Landlock et seccomp posés par le superviseur, proxy dans un conteneur de sortie, contrôle sans socket IP, refus de démarrer sans Landlock ABI 4) ; deux listes de sortie (noms, tunnels fixes port local → hôte:port) dans une ConfigMap d'agf-iac-flux-apps, au départ les noms d'adr-032 sans tunnel ; joindre une base ou une IP de plus : plus tard.
  - Raison : retenu du session log
  - Décidé par : product owner d'agf-studio

Origine : architecture · kept · 2026-11-24 · - · r1
- **d143** · 2026-11-24 · [déclaré] 2026-11-24, après le deuxième tour de revue : A, on ne travaille que sur le GitLab de l'entreprise, donc aucune destination GitHub hors des points de service de Copilot (liste du CLI au plus juste, api.github.com seulement si l'essai SP-1 montre que le CLI l'exige, et alors la question revient au product owner) ; B, l'auxiliaire est confiné comme le CLI, par son propre port du proxy vers le seul GitLab de l'entreprise ; C, le port du proxy et ceux des tunnels, ouverts vers tout hôte par Landlock, sont pris dans une plage qu'aucun service de agf n'expose, et l'essai SP-1 montre qu'une IP externe et un service du namespace sur ces ports sont injoignables.
  - Raison : retenu du session log
  - Décidé par : product owner d'agf-studio

Origine : architecture · kept · 2026-11-24 · - · r1
- **d144** · 2026-11-24 · [observé] 2026-11-24, sonde de confinement combinée (Job de agf, nœud ip-172-19-101-1, Bottlerocket 6.18.56, Landlock ABI 7, net.ipv4.tcp_fastopen=1, net.mptcp.enabled=1 ; script /tmp/confine-probe/probe2.py) : sans confinement, TCP, TCP Fast Open (sendto MSG_FASTOPEN) et MPTCP joignent temporal-frontend:7233 et le service de métadonnées ; sous Landlock seul (connect vers le seul port 18888), TCP et Fast Open répondent EACCES mais MPTCP joint Temporal et le service de métadonnées (contournement), SCTP n'aboutit pas (délai), UDP et DNS passent ; sous Landlock et le filtre seccomp en liste d'autorisation (AF_UNIX ; AF_INET/AF_INET6 en SOCK_STREAM, protocole 0 ou 6 ; MSG_FASTOPEN, TCP_FASTOPEN_CONNECT, TCP_ULP et io_uring_setup refusés ; x86_64 seul, x32 tué), le port permis s'ouvre et tout le reste est refusé (EACCES ou EPERM), DNS compris. Sur un noyau local 7.0 (linuxkit), Fast Open sous Landlock seul aboutissait.
  - Raison : retenu du session log
  - Décidé par : Architect

## Questions ouvertes

Origine : architecture · dropped · - · - · r1
- **q2** · 2026-10-20 · dropped · Quelle règle fixe ce qui entre dans le journal, qui ne s'efface pas, et ce qui reste dans une table effaçable ? Aujourd'hui seul le texte des commentaires est effaçable (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/GdprErasureService.java, qui précise que l'effacement n'affecte jamais event_log), alors que event_log garde l'identifiant OIDC de l'acteur et que cap-donnees-personnelles annonce la suppression des identifiants d'annuaire du journal. Le rôle d'écriture du journal, limité à INSERT et SELECT, interdit aussi toute pseudonymisation après coup.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : La question portait sur le journal d'approbations et l'effacement des données personnelles : adr-013 retire le journal signé et la capability cap-donnees-personnelles est retired.

Origine : architecture · dropped · - · - · r1
- **q4** · 2026-10-20 · dropped · Est-il acceptable que l'échec de la copie WORM n'interrompe pas la requête (fail-open, après commit) ? EventLogWriter journalise l'erreur et continue, en renvoyant l'alerte à une requête de jointure qui n'existe pas dans le code (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java), alors que la preuve doit survivre à la perte de la base (scénario d'acceptation sur la suppression du dépôt, D1.2 du planning). Le commentaire du code renvoie à une décision du sponsor non datée et non retrouvée dans les documents.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : La question portait sur la copie WORM : adr-013 la retire.

Origine : architecture · dropped · - · - · r1
- **q5** · 2026-10-20 · dropped · Les réglages de session du code sont-ils voulus ? Le planning fixe un cookie préfixé __Host-, SameSite Strict, une inactivité de 30 minutes et une durée absolue de 8 heures (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D2.3, 2026-05-10) ; le code pose SameSite Lax et ne configure aucun délai (bmad-ihm:backend/src/main/resources/application.yml, bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auth/SecurityConfig.java).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : La question portait sur le cookie de session : adr-003 retire l'authentification et la session.

Origine : architecture · dropped · - · - · r1
- **q8** · 2026-10-20 · dropped · Quel est l'annuaire d'authentification du produit : Ping Identity ou ForgeRock ? Le planning, le code et la capability cap-acces disent Ping Identity (bmad-ihm:backend/src/main/resources/application.yml) ; le README annonce un OIDC ForgeRock (bmad-ihm:README.md, section Stack cible) et la contrainte d'entreprise ck:7-securite#7-6-oidc-oauth2@6630f5f décrit un fournisseur d'entreprise propre. La capability et l'architecture supposent aujourd'hui Ping Identity.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : La question portait sur l'annuaire Ping Identity ou ForgeRock : adr-003 retire l'authentification.

Origine : architecture · dropped · - · - · r1
- **q9** · 2026-10-20 · dropped · Le sponsor confirme-t-il la projection des demandes de modification dans artifact_index avec le discriminant source_type (git ou native) ? L'arbitrage du 2026-09-20 la recommandait en demandant une confirmation explicite avant le développement (bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-09-20.md, section 2.4) ; elle est livrée (bmad-ihm:db/migration/V000000000028__add_source_type_to_artifact_index.sql) sans trace de confirmation dans les sources lues.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : La question portait sur la projection des demandes de modification : cap-demandes-modification est retired et adr-018 retire l'index.

Origine : architecture · dropped · - · - · r1
- **q11** · 2026-10-20 · dropped · Deux écritures simultanées dans le journal peuvent-elles lire le même hash précédent et fourchonner la chaîne ? EventLogWriter lit la dernière entrée par SELECT ... ORDER BY ts_utc DESC LIMIT 1 puis insère, sous isolation REPEATABLE_READ, sans verrou sur la chaîne (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java) ; la chaîne est globale à l'instance. [hypothèse] aucun test lu ne couvre l'écriture concurrente.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : La question portait sur la chaîne de hash du journal : adr-013 la retire.

Origine : architecture · dropped · - · - · r1
- **q13** · 2026-10-20 · dropped · Comment se construit l'identifiant source_event_id d'une entrée du journal pour chaque type d'événement ? La règle d'unicité (source, source_event_id) est décidée (adr-023), mais aucune convention n'est écrite : une clé sans l'acteur a fait fusionner deux approbations distinctes d'une demande de modification et bloqué le contrôle à quatre yeux, corrigé dans ApprovalService (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalService.java, commentaire de la Story 5.12). Deux services respectant l'unicité peuvent encore se tromper de clé.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : La question portait sur la clé source_event_id du journal : adr-013 retire le journal et adr-023 retire l'ingestion des événements.

Origine : architecture · dropped · - · - · r1
- **q3** · 2026-10-20 · dropped · Quelle est la cible d'hébergement réelle et qui la valide ? Le planning décrit un cluster Kubernetes managé sur AWS à Paris, une base managée multi-AZ, un déploiement par Helm, des images signées et une reprise sur Francfort (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D5.1 à D5.13, 2026-05-10) ; le code n'a que deux modules Terraform (réseau sur deux zones, stockage WORM), des étapes de construction et de déploiement vides dans la CI et aucun environnement (bmad-ihm:infra/README.md, bmad-ihm:.gitlab-ci.yml), et le README annonce « on-prem ou tenant AWS UE dédié » (bmad-ihm:README.md). De plus, la contrainte d'entreprise ck:4-bases-de-donnees-offre-de-service@3988ff9 demande une validation du choix de base par l'équipe responsable des bases : aucune source ne dit qu'elle a eu lieu (non vérifié).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : La cible d'hébergement de BMAD-IHM (cluster, base managée) et la validation de la base ne valent plus : adr-018 retire la base ; l'accès d'un déploiement partagé est dans architecture#q17 et prd#q11.

Origine : architecture · dropped · - · - · r1
- **q6** · 2026-10-20 · dropped · Quelles conventions d'API gouvernent : celles du planning ou la contrainte d'entreprise ck:2-architecture#2-3-conception-d-api-rest@a02aa42 ? Le planning retient des réponses sans enveloppe, des erreurs RFC 9457 et une pagination par curseur (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D3.3, D3.5 et section Format Patterns, 2026-05-10) ; la contrainte demande une enveloppe data, un format d'erreur avec code applicatif et référence de log, et une pagination par offset sous 10 000 éléments. Le code suit le planning (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ArtifactPage.java) ; aucune exception à la contrainte n'est écrite.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : Les conventions d'API comparées étaient celles du code de BMAD-IHM : l'API d'agf-studio est nouvelle, la question est reposée dans architecture#q19.

Origine : architecture · dropped · - · - · r1
- **q7** · 2026-10-20 · dropped · Les décisions du planning sur la description OpenAPI du contrat (springdoc avec contrôle Spectral en CI, D3.2) et sur la mise à jour en direct de la piste d'audit par Server-Sent Events (D3.6), toutes deux du 2026-05-10 dans bmad-ihm:_bmad-output/planning-artifacts/architecture.md, sont-elles abandonnées ou seulement en attente ? Le code n'a ni dépendance OpenAPI ni point d'entrée text/event-stream (bmad-ihm:backend/pom.xml, bmad-ihm:frontend/package.json).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : OpenAPI et les événements poussés étaient des décisions du planning de BMAD-IHM : la documentation de l'API d'agf-studio est reposée dans architecture#q19, et aucun événement poussé n'est prévu (adr-023).

Origine : architecture · dropped · - · - · r1
- **q10** · 2026-10-20 · dropped · Comment le produit s'exploite-t-il : supervision, traces et logs ? Le planning prévoit Prometheus et Grafana, des traces OpenTelemetry, des logs JSON vers la pile de la banque et des alertes sur la rupture de chaîne (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D3.10, D5.8 et D5.9, 2026-05-10) ; le code expose seulement /actuator/prometheus et ne contient ni exporteur OpenTelemetry ni encodeur de logs JSON (bmad-ihm:backend/pom.xml), et la pile de logs de la banque reste à confirmer par le sponsor selon le planning lui-même.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : L'exploitation décrite était celle de BMAD-IHM (supervision de la chaîne de preuve) : la première livraison tourne en local, et la supervision est reportée dans le document.

Origine : architecture · corrected · - · - · r1
- **q1** · 2026-10-20 · open · Les services d'application doivent-ils rester en JDBC direct et importer des classes d'adapter, ou passer par des ports comme le prévoient le document de planification (ports de dépôt) et la contrainte d'entreprise ck:2-architecture#2-1-architecture-hexagonale-java@4853a77 ? Aujourd'hui EventLogWriter et ApprovalService utilisent JdbcTemplate (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java), ChangeProposalService importe adapter.out.persistence (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/change/ChangeProposalService.java), et le seul test d'architecture de dépendance ne garde que le domaine. À trancher aussi : garder les noms de paquets adapter/in et adapter/out du code, ou ceux du planning et de la contrainte (infrastructure).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20

Origine : architecture · dropped · - · - · r1
- **q14** · 2026-10-20 · dropped · Garder Angular 20, Spring Boot 3.5 et Java 21 est-il une exception aux contraintes d'entreprise, et faut-il l'écrire comme telle ? La contrainte ck:6-developpement-frontend-angular@7599d1c donne Angular 19.x, TypeScript 5.8 et Node 24, et ck:3-developpement-backend-java#3-1-stack-technique@636d758 donne Java 25 et Spring Boot 4.x ; le code a Angular 20.3, TypeScript 5.9, Java 21 et Spring Boot 3.5.3 (bmad-ihm:frontend/package.json, bmad-ihm:backend/pom.xml) et le cadrage garde ce socle « pour l'instant » [déclaré]. Aucune décision de type exception n'est écrite : la date de revue et le risque sont à donner par le product owner.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : Remplacée par l exception adr-002, qui enregistre l écart de version avec les standards d entreprise, son risque et sa date de revue.

Origine : architecture · dropped · - · - · r1
- **q12** · 2026-10-20 · dropped · Quelle est la politique de montée de version des composants épinglés ? Le planning note que le support open source de Spring Boot 3.5 s'arrête le 2026-06-30 et celui d'Angular 20 le 2026-11-28 (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, section Starter Template Evaluation, 2026-05-10) ; le code épingle Spring Boot 3.5.3 et Angular 20.3.26 (bmad-ihm:backend/pom.xml, bmad-ihm:frontend/package-lock.json). Ces dates n'ont pas pu être revérifiées sur le web dans cette exécution (non vérifié).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : Remplacée par l exception adr-002 : les dates de fin de support du planning y sont dans le risque, avec la revue au 2026-11-15, plus tôt que la date d Angular 20 ; la question était datée du 2026-11-20 et son responsable, sponsor, est un rôle de l ancienne direction que correct ne peut pas changer.

Origine : architecture · dropped · - · - · r1
- **q18** · 2026-10-20 · dropped · adr-013 et adr-024 sont-elles remplacées ? Elles décrivent la revue de gouvernance après merge, l'écriture limitée à un commentaire de commit et les demandes de modification natives de la chaîne de preuve ; la demande de coordination ne les liste pas parmi les décisions remplacées, et elles ne régissent aucune capability active. Elles restent en place et décrivent le code hérité (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalService.java, bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/change/ChangeProposalService.java) ; adr-024 reste vraie par sa borne, puisque adr-017 n'écrit jamais dans git.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : adr-013 et adr-024 remplacent adr-013 et adr-024 : la question est tranchée par la demande de coordination.

Origine : architecture · dropped · - · - · r1
- **q16** · 2026-10-20 · dropped · Quel runtime pour la discussion avec le super agent : Claude Agent SDK, Copilot SDK ou proxy LiteLLM de l'entreprise (prd#q10) ? Les skills de la méthode ne tournent aujourd'hui que dans Claude Code ou Copilot (agf-method/help/agents.md), ce qui contraint le choix : un runtime qui ne les charge pas ne ferait pas agir le super agent sur un artefact. La discussion est hors de la première feature (prd#d7) ; aucun composant n'est prévu pour elle dans cette architecture.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : Doublon, et dépassée par la réorientation (prd#d12, prd#d13) : elle ne visait que le super agent et proposait des SDK et un proxy ; le choix du harnais réutilisé est porté par architecture#q24.

Origine : architecture · dropped · - · - · r1
- **q17** · 2026-10-20 · dropped · Quelle décision d'accès faut-il avant un déploiement partagé ? adr-003 laisse la première livraison sans authentification, pour un usage local ou d'une seule équipe ; le PRD ne dit pas si agf-studio tourne dans le réseau de l'entreprise (prd#q11), et la contrainte ck:7-securite#7-6-oidc-oauth2@6630f5f impose Authorization Code avec PKCE dès qu'il y a un OIDC.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : Tranchée par adr-003 (connexion GitHub OAuth avec les comptes gérés de l'entreprise, appartenance à l'organisation, habilitation par trigramme) et adr-022 (un seul trigramme au MVP) ; la conformité PKCE reste dans architecture#q25. Le script ne permet pas de répondre à une question de l'architecture par une ADR, d'où l'abandon avec renvoi.

Origine : architecture · dropped · - · - · r1
- **q24** · 2026-10-20 · dropped · Le Copilot SDK (Copilot CLI piloté en mode serveur, un client par utilisateur, authentification OAuth GitHub, usage facturé à l'abonnement Copilot de chaque utilisateur [document] docs.github.com/en/copilot/how-tos/copilot-sdk/set-up-copilot-sdk/github-oauth) convient-il comme harnais réutilisé (prd#d13) ? Retenu comme piste par le product owner, tous les PO et BA ayant une licence Copilot [déclaré] (2026-10-20). À prouver : (1) Copilot CLI en mode serveur charge les agents et les skills d'agf-method depuis l'espace ; (2) les politiques de l'organisation GitHub autorisent le CLI et les modèles voulus, compatibles avec les restrictions d'IP et le SSO, depuis le poste puis depuis EKS (prd#d21) ; (3) le stockage et le renouvellement des jetons GitHub respectent les contraintes de sécurité de l'entreprise ; (4) les conditions d'utilisation permettent ce mode d'usage ; (5) le risque de la préversion du SDK est acceptable. Devient bloquante pour la première feature qui fait discuter un agent ; les points 1 et 2 se prouvent par un spike.
  - Posée par : product owner d'agf-studio
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : Dépassée par la revue du 2026-10-20 : le Copilot SDK est en disponibilité générale (adr-024) et Copilot CLI charge les skills de .github/skills ; les points encore à prouver sont repris dans une nouvelle question.

Origine : architecture · dropped · - · - · r1
- **q25** · 2026-10-20 · dropped · Comment l'architecture tient-elle l'identité du MVP sur serveur (prd#d24) ? À fixer et à prouver : (1) la connexion « Se connecter avec GitHub » (comptes gérés, SSO de l'entreprise) respecte ck:7-securite#7-6-oidc-oauth2 (Authorization Code avec PKCE) ou demande une exception ; (2) l'application OAuth est autorisée par l'organisation GitHub de l'entreprise, et les IP de sortie d'EKS par ses restrictions d'IP ; (3) agf-studio vérifie que l'utilisateur appartient à l'organisation GitHub de l'entreprise ; (4) le jeton GitHub n'est gardé qu'en mémoire le temps de la session ; (5) les deux jetons GitLab de l'espace (lecture et écriture sur le vault, lecture seule sur le code) sont rangés dans un gestionnaire de secrets, leur expiration est signalée au tech lead avant l'échéance, et ils sont supprimés à la fermeture de l'espace ; (6) chaque commit et chaque merge request du bot GitLab nomme l'utilisateur qui l'a demandé ; (7) chaque session d'agent ne reçoit que les jetons de son utilisateur et de son espace. La délégation GitLab par utilisateur est l'étape suivante.
  - Posée par : product owner d'agf-studio
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : Revue du 2026-10-20 : ses points sont tranchés par adr-003, adr-024, adr-018 et adr-019 (jetons chiffrés en base et non dans un gestionnaire de secrets, contrairement à son point 5) ; la conformité de la connexion GitHub à la règle OIDC de l'entreprise est reprise dans une nouvelle question.

Origine : architecture · dropped · - · - · r1
- **q15** · 2026-10-20 · dropped · Le nom de l'auteur d'une modification s'affiche-t-il tel que git l'enregistre, sous pseudonyme ou remplacé par un rôle ? Le cadrage veut voir « qui a modifié et quand » [déclaré] ; la méthode écrit les personnes par rôle dans le vault et ne pseudonymise que ses logs (rapport d'analyse 03, partie B2), et les commits d'un vault portent la même identité quel que soit l'agent. adr-017 montre le nom de git tel quel en attendant la réponse [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : Réglée par adr-017 : l'auteur d'une modification s'affiche tel que git l'enregistre (prd#d30) ; la question ne peut pas être « answered » par le script, qui n'accepte pas un adr comme réponse

Origine : architecture · dropped · - · - · r1
- **q23** · 2026-10-20 · dropped · Le product owner confirme-t-il les décisions que la coordination a proposées ? Sont à confirmer : adr-012 à adr-013, adr-007 à adr-017, adr-023 à adr-016, adr-015 à adr-016 et l'exception adr-002 ; chacune porte « Décidé par : exécution headless » tant qu'il ne les a pas confirmées, ce qui est une porte avant le statut active.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-15
  - Raison : Confirmation par délégation du product owner d'agf-studio (2026-10-21) des décisions adr-012 à adr-013, adr-007 à adr-017, adr-023 à adr-016, adr-015 à adr-016 et de l'exception adr-002 ; la mention « exécution headless » reste, la méthode n'offrant pas d'entrée de confirmation

Origine : architecture · dropped · - · - · r1
- **q34** · 2026-10-21 · dropped · Les emplacements du Paradigme, des Conventions, de la Pile technique et de la Carte capabilities → architecture nomment encore bmad-ihm (backend/src/main/java/tech/bank/bmadihm/…, frontend/src/app/) alors que les repositories du produit sont agf-studio-back et agf-studio-front (ftr-003#d9), qui n'ont encore aucun code [observé]. Quels paquets et quels dossiers le back end et le front gardent-ils, et les conventions [ADOPTÉ] lues dans bmad-ihm valent-elles encore ? La décision adr-004 corrige le seul chemin du fichier OpenAPI.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - Raison : Réglée le 2026-10-21 : les sections Paradigme, Conventions, Pile technique et Carte capabilities → architecture nomment agf-studio-back et agf-studio-front [observé] ; le script n'accepte pas une réponse sans décision d<n>

Origine : architecture · corrected · - · - · r1
- **q33** · 2026-10-20 · open · Quels contrats de l'API la plateforme ajoute-t-elle (espaces et leur setup, jetons, repositories liés, connexion, conversations et relecture « OK », progression, usage), et quelle feature les écrit dans son dossier contracts/ (adr-004) ? La section Contrats ne liste encore que les routes de lecture du vault.
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20

Origine : architecture · dropped · - · - · r1
- **q30** · 2026-10-20 · dropped · Que reste-t-il à prouver pour le Copilot SDK comme harnais (prd#d13, adr-024) ? (1) Copilot CLI charge les agents d'agf-method (.github/agents), en plus des skills de .github/skills, déjà confirmé ; (2) les politiques de l'organisation GitHub autorisent le CLI et les modèles voulus, avec les restrictions d'IP, depuis le poste puis depuis EKS ; (3) un Copilot CLI tourne dans un conteneur de session piloté à distance par le SDK Java ; (4) les conditions d'utilisation permettent ce mode d'usage. Les points 1 à 3 se prouvent par un spike.
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : Spike spk-001 du 2026-10-21 : points 1 et 2 tenus depuis le poste, point 3 tenu en deux moitiés (jonction setCliUrl à exercer par sty-020), point 2 depuis EKS porté par q28, point 4 au product owner ; rapport src-006

Origine : architecture · answered · - · - · r1
- **q37** · 2026-10-22 · answered · adr-025 étend à la connexion éteinte deux règles que les stories de ftr-002 ne citent pas : le jeton Copilot passe au conteneur de session par son entrée standard, et le diff est contrôlé contre les secrets avant chaque commit ; ftr-002 cite encore adr-025. Faut-il mettre à jour sty-020, sty-022 et sty-024 (citations et critères) avant leur construction, ou livrer ces deux règles dans ftr-007 seulement ?
  - Posée par : Architect (agf-architecture, séance du product owner d'agf-studio)
  - Responsable : Architect
  - Bloquante : non
  - Réponse : architecture#d10
  - Texte de la réponse : Les deux règles d'adr-025 communes au profil local valent pour ftr-002, connexion éteinte : le jeton Copilot passe au conteneur de session par son entrée standard (adr-005), et le diff d'une conversation est contrôlé contre les secrets avant chaque commit, un diff refusé le disant dans la conversation ; elles se livrent dans ftr-002, pas seulement dans ftr-007. Le contrat conversations de ftr-002 cite adr-025 d'avant le regroupement, et les stories sty-020, sty-022 et sty-024 sont à reprendre sur ces deux règles avant leur construction.

Origine : architecture · answered · - · - · r2
- **q33** · 2026-10-20 · answered · Quels contrats de l'API la plateforme ajoute-t-elle (espaces et leur setup, jetons, repositories liés, connexion, conversations et relecture « OK », progression, usage, runs de la factory), et quelle feature les écrit dans son dossier contracts/ (adr-004) ? La section Contrats ne liste encore que les routes de lecture du vault, celles des conversations et le contrat `runs` à écrire (adr-014).
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Réponse : architecture#d11
  - Texte de la réponse : Les contrats de la plateforme sont nommés dans la section Contrats de l'architecture, chacun avec la feature qui l'écrit dans son dossier contracts/ (adr-004) : conversations, conversation-stream et conversation-review par ftr-002 ; space-setup et space-progress par ftr-004 ; repositories par ftr-005 ; session, spaces et space-gitlab-tokens par ftr-007 ; neurones-token et neurones-links par ftr-009 ; vault-graph, refresh et runs restent à écrire par la feature qui les porte.

Origine : architecture · dropped · - · - · r1
- **q26** · 2026-10-20 · dropped · Comment agf-studio lit-il l'appartenance d'un utilisateur au groupe de l'annuaire d'un trigramme (prd#d26), alors que la connexion passe par GitHub (prd#d24) ? Piste [hypothèse] : avec les comptes GitHub gérés, les groupes du fournisseur d'identité peuvent être reliés à des équipes GitHub, qu'agf-studio lirait avec le jeton de l'utilisateur ; sinon, un accès en lecture à l'annuaire de l'entreprise. À vérifier avec l'équipe qui administre l'entreprise GitHub et l'annuaire.
  - Posée par : product owner d'agf-studio
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : Ses prémisses sont remplacées : prd#d24 et prd#d26 sont remplacées par prd#d30 et prd#d28, et sur le poste la liste de logins de la configuration tient lieu d'habilitation (prd#d41, adr-005). La question reste pour la tranche partagée et est reposée sur ces décisions.

Origine : architecture · dropped · - · - · r1
- **q35** · 2026-10-21 · dropped · Comment le back end d'agf-studio atteint-il l'orchestrateur pour lancer un run et en lire l'état (adr-014) ? Aujourd'hui un run se lance par la commande `agf-run` sur Temporal et ses événements sont écrits dans des fichiers du dossier de run [document] (~/dev/agentic-factory/repositories/agf-orchestrator/README.md, sections « Run a product queue » et « A run ») ; aucune API n'existe. Pistes [hypothèse] : la commande et la lecture des dossiers de run sur le poste (profil local), puis une API de l'orchestrateur ou un appel du client Temporal depuis le réseau du back end sur EKS (réseau, authentification et identité de l'utilisateur demandeur à fixer, architecture#q28).
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : Sa prémisse adr-014 est regroupée dans adr-014 ; la question est reposée sur adr-014 et prd#d41 en architecture#q39.

Origine : architecture · answered · 2026-10-31 · - · r1
- **q42** · 2026-10-31 · answered · Comment le pod de session d'adr-024 se transpose-t-il sur le poste (Docker : réseau partagé entre les deux conteneurs, volumes vault/, code/ et git/, accès du back end au moteur Docker, jetons par un canal équivalent au secret Kubernetes), et quelle ADR remplace adr-025 (worktrees dans ~/.agf-studio/, credentials git du poste jamais passés à un conteneur, push connexion éteinte) pour que la version locale rejoigne la cible ? Jusqu'à cette ADR, la version locale suit adr-024 telles qu'écrites (ligne d'Écarts).
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-15
  - Réponse : architecture#d59
  - Texte de la réponse : Réponse à architecture#q42 : le pod de session d'adr-024 se transpose sur le poste par adr-025, qui porte la règle regroupée. Deux conteneurs Docker par conversation, le CLI dans l'espace réseau de l'auxiliaire, sur un réseau Docker propre à la conversation où seul le back end est relié ; volumes nommés vault/, code/, git/ et check/ supprimés avec le pod ; secrets par un seul attach de lancement sur l'entrée standard ; seul le back end atteint le moteur Docker, par sa socket, sur les ressources labellisées de son instance ; un seul jeton du vault en lecture et en écriture, sans repli sur les credentials git du poste ; aucun clone de code chez le back end ; API locale fermée aux sessions par un jeton de lancement. Le profil local entre en vigueur avec la feature qui construit l'auxiliaire sur Docker, sauf le jeton de lancement, en vigueur dès l'acceptation.

Origine : architecture · corrected · 2026-10-31 · Architect · r1
- **q27** · 2026-10-20 · open · Comment tenir la fusion par le bot (prd#d30) : le jeton de projet GitLab du vault a-t-il le droit de fusionner dans la branche principale malgré sa protection, et avec quel rôle ; comment l'agent résout-il un conflit sur un artefact sans casser son frontmatter ni ses entrées (check.py après résolution) ; et comment deux conversations qui finissent en même temps sont-elles fusionnées l'une après l'autre ?
  - Posée par : product owner d'agf-studio
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20

Origine : architecture · corrected · 2026-10-31 · Architect · r2
- **q1** · 2026-10-20 · open · Le test d'architecture doit-il garder plus que la règle du domaine, et quels noms de paquets garder ? Aujourd'hui le seul test de dépendance ne garde que le domaine (bmad-ihm:backend/src/test/java/tech/bank/bmadihm/architecture/HexagonalArchitectureTest.java), des services d'application importent des classes d'adapter, et le planning et la contrainte ck:2-architecture#2-1-architecture-hexagonale-java@4853a77 nomment la couche externe infrastructure là où le code a adapter/in et adapter/out. La question du JDBC direct tombe avec la base (adr-018).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20

Origine : architecture · corrected · 2026-10-31 · Architect · r1
- **q36** · 2026-10-21 · open · Le runtime des conversations (adr-024, adr-014) et le lanceur de la factory partagent-ils une même image de conteneur et un même profil de harnais ? Les deux font tourner un Copilot CLI dans un conteneur avec les skills d'agf-method ; l'orchestrateur construit une image de base et un harnais par recette, avec des profils d'identifiants nommés (copilot-subscription, etc.) [document] (~/dev/agentic-factory/repositories/agf-orchestrator/README.md, sections « Environment » et « The harness contract »), alors qu'agf-studio prévoit sa propre image de session qui n'existe pas encore (adr-024). Les partager réduirait la duplication d'adr-014 mais lie le calendrier d'agf-studio à celui de l'orchestrateur ; à trancher avant d'écrire l'image de session.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20

Origine : architecture · corrected · 2026-10-31 · Architect · r1
- **q22** · 2026-10-20 · open · L'action « actualiser » existe-t-elle dans l'expérience, ou faut-il retirer la route refresh ? adr-018 la garde comme recalcul forcé du cache, mais EXPERIENCE.md ne la décrit pas et aucun requirement ne la demande.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - À revoir le : 2026-11-15

Origine : architecture · corrected · 2026-10-31 · Architect · r1
- **q28** · 2026-10-20 · open · Quelles sont les pratiques de l'entreprise pour EKS, Kubernetes et CloudFront (compte AWS, réseau, ingress, volumes persistants, images autorisées, sortie vers GitHub et GitLab) ? Elles sont non documentées dans les contraintes d'entreprise : à demander à l'équipe qui gère AWS avant le déploiement partagé (adr-015, prd#q15).
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20

Origine : architecture · corrected · 2026-11-01 · - · r2
- **q22** · 2026-10-20 · open · L'action « actualiser » existe-t-elle dans l'expérience, ou faut-il retirer la route refresh ? adr-023 la gardent comme relecture forcée du remote, mais EXPERIENCE.md ne la décrit pas et aucun requirement ne la demande.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - À revoir le : 2026-11-15

Origine : architecture · corrected · 2026-11-01 · - · r1
- **q29** · 2026-10-20 · open · L'équipe ABD valide-t-elle MongoDB pour agf-studio (conteneur en local, MongoDB Atlas sur AWS, adr-018) ? La contrainte ck:4-bases-de-donnees-offre-de-service@3988ff9 impose de la contacter avant tout choix ou provisionnement.
  - Posée par : Architect
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20

Origine : architecture · corrected · 2026-11-01 · - · r1
- **q32** · 2026-10-20 · open · Spring Boot 3.5 n'est plus maintenu en open source depuis le 2026-06-30 (3.5.16, dernière version) [document] (spring.io, 2026-06-25) : la revue de l'exception adr-002 du 2026-11-15 passe-t-elle à Spring Boot 4, et donc à la version de Spring Data MongoDB qui va avec (adr-018), avant la première story ?
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-15

Origine : architecture · corrected · 2026-11-01 · - · r2
- **q36** · 2026-10-21 · open · Le runtime des conversations (adr-024, adr-014) et le lanceur de la factory partagent-ils une même image de conteneur et un même profil de harnais ? Les deux font tourner un Copilot CLI dans un conteneur avec les skills d'agf-method ; l'orchestrateur construit une image de base et un harnais par recette, avec des profils d'identifiants nommés [document] (README d'agf-orchestrator, sections « Environment » et « The harness contract »), alors qu'agf-studio a sa propre image de session, en prototype seulement (spk-001), et une image d'auxiliaire git à construire. Les partager réduirait la duplication d'adr-014 mais lie le calendrier d'agf-studio à celui de l'orchestrateur ; à trancher avant d'écrire l'image de session définitive.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20

Origine : architecture · corrected · 2026-11-01 · - · r1
- **q39** · 2026-10-22 · open · Comment le back end d'agf-studio atteint-il l'orchestrateur pour lancer un run et en lire l'état, par le port FactoryRunPort d'adr-014 ? Aujourd'hui un run se lance par la commande `agf-run` sur Temporal et ses événements sont écrits dans des fichiers du dossier de run [document] (README d'agf-orchestrator, sections « Run a product queue » et « A run ») ; aucune API n'existe. Pistes [hypothèse] : la commande et la lecture des dossiers de run sur le poste (tranche locale, prd#d41), puis une API de l'orchestrateur ou le client Temporal depuis le réseau du back end sur EKS (réseau, authentification et identité de l'utilisateur demandeur à fixer, architecture#q28).
  - Posée par : Architect (agf-architecture, séance du product owner d'agf-studio)
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20

Origine : architecture · corrected · 2026-11-01 · - · r1
- **q44** · 2026-10-31 · open · Comment un fichier joint contrôlé par le back end arrive-t-il dans inbox/ de la copie de travail d'une conversation qui tourne dans un pod de session ? adr-007 le fait déposer par le back end dans le worktree, mais adr-024 ne donne au back end aucun système de fichiers de conversation et adr-025 exclut docker cp et tout montage ; piste notée par le product owner, non prioritaire : un dépôt dans la conversation puis un stockage avec empreinte, remis par un ordre de l'auxiliaire git. Mis de côté par le product owner le 2026-10-31 ; à trancher avec l'ADR consolidée C02 qui remplacera adr-007.
  - Posée par : Architect
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20

Origine : architecture · dropped · 2026-11-01 · - · r1
- **q46** · 2026-11-01 · dropped · Comment le back end lit-il les informations clés d'un repository lié (branche principale du remote, dernier commit de la branche déclarée : identifiant, date, message, auteur) sans clone, avec le jeton du code en lecture seule (req-066) ? Une commande `git ls-remote` donne les branches et leur révision mais ni date, ni message, ni auteur ; l'API GitLab les donne et devient une interface consommée de plus (ARCHITECTURE.md, Interfaces), avec son spec épinglé, son délai et sa limite de débit. À trancher avant la story qui lie un repository ; le contrat space-code-repositories dépend de la réponse.
  - Posée par : Analyst
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : Sans objet : le back end clone les repositories de code liés (architecture#d89), la lecture des branches ne passe pas par un appel GitLab sans clone.

Origine : architecture · answered · 2026-11-03 · product owner d'agf-studio (relais de l'entreprise) · r2
- **q27** · 2026-10-20 · answered · Le jeton du vault a-t-il le droit de pousser en avance rapide sur la branche principale protégée de GitLab, et avec quel rôle minimal de son compte ? adr-024 fixe les prérequis de protection (main et agf-studio/*), la fusion en avance rapide et la résolution des conflits par le super agent arbitrée par l'utilisateur ; adr-024 sérialise les fusions d'un espace par le verrou d'espace ; adr-024 fait corriger par le super agent une erreur du contrôle. Reste seulement ce droit, qu'adr-025 tient pour [hypothèse] faute de pouvoir le vérifier sans pousser.
  - Posée par : product owner d'agf-studio
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Réponse : architecture#d107
  - Texte de la réponse : [déclaré] (product owner d'agf-studio, relais de l'entreprise, 2026-11-03) Réponse à architecture#q27 : oui, le jeton du vault peut pousser en avance rapide sur la branche principale protégée de GitLab, avec le rôle Developer ou Maintainer, le plus bas que permettent les réglages de protection de la branche.

Origine : architecture · answered · 2026-11-03 · product owner d'agf-studio (relais de l'entreprise) · r2
- **q29** · 2026-10-20 · answered · L'équipe ABD valide-t-elle MongoDB pour agf-studio (conteneur en local, MongoDB Atlas sur AWS, adr-018) ? La contrainte ck:4-bases-de-donnees-offre-de-service@3988ff9 impose de la contacter avant tout choix ou provisionnement.
  - Posée par : Architect
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Réponse : architecture#d108
  - Texte de la réponse : [déclaré] (product owner d'agf-studio, relais de l'entreprise, 2026-11-03) Réponse à architecture#q29 : oui, l'équipe ABD valide MongoDB pour agf-studio (adr-018), au sens de ck:4-bases-de-donnees-offre-de-service@3988ff9.

Origine : architecture · answered · 2026-11-03 · product owner d'agf-studio (relais de l'entreprise) · r1
- **q31** · 2026-10-20 · answered · La connexion par GitHub OAuth (adr-003) respecte-t-elle ck:7-securite#7-6-oidc-oauth2@6630f5f (Authorization Code avec PKCE, validation d'un jeton OIDC signé, durées de vie de la doctrine) ? GitHub OAuth n'est pas un fournisseur OIDC : si la conformité ne se prouve pas, il faut demander une dérogation à la sécurité de l'entreprise, enregistrée en décision de type exception, avant tout déploiement partagé.
  - Posée par : Architect
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Réponse : architecture#d109
  - Texte de la réponse : [déclaré] (product owner d'agf-studio, relais de l'entreprise, 2026-11-03) Réponse à architecture#q31 : oui, la connexion par GitHub OAuth (adr-003) respecte la doctrine ck:7-securite#7-6-oidc-oauth2@6630f5f ; aucune dérogation à la sécurité n'est à demander.

Origine : architecture · answered · 2026-11-11 · coordination · r1
- **q50** · 2026-11-11 · answered · Comment adr-031 change-t-il deux phrases d'adr-015 et trois d'adr-016 ? Le template d'un adr ne connaît que `supersedes`, un seul adr remplacé, et remplacer en entier adr-015 et adr-016 obligerait adr-031 à reprendre le limiteur, les échéances et la mutualisation. adr-031 les garde donc `accepted` et cite chaque phrase remplacée dans sa Règle (précédent : architecture#d65, qui a regroupé ces adrs). À confirmer par l'architecte : ce renvoi dans le texte suffit, ou adr-015 et adr-016 sont regroupés dans un adr qui les remplace.
  - Posée par : exécution headless
  - Responsable : architect
  - Bloquante : non
  - Réponse : architecture#d121
  - Texte de la réponse : [hypothèse] La convention de texte tient pour adr-031 : il cite les phrases d'adr-015 et d'adr-016 qu'il change et les deux restent `accepted` (précédent architecture#d65). L'écart est déposé comme écart de la méthode par la coordination.

Origine : architecture · answered · 2026-11-11 · reviewer · r1
- **q48** · 2026-11-11 · answered · La revue adversaire d'adr-031 (deux unités qui obéissent à la lettre à la règle d'acceptation et au registre par vault, et divergent) n'a pas tourné : cette exécution headless n'a ni sous-agent ni contexte neuf. Un relecteur indépendant la lance avant l'acceptation d'adr-031 ; deux pistes à attaquer d'office : la fraîcheur du registre quand les fichiers de la méthode changent entre deux requêtes, et une sortie dont la forme passe les trois conditions et dont le sens a changé.
  - Posée par : exécution headless
  - Responsable : reviewer
  - Bloquante : non
  - Réponse : architecture#d123
  - Texte de la réponse : Verdict global : excellent — adr-031 est accepté : relecture indépendante R03a du 2026-11-11, à contexte neuf et en lecture seule, de adr-031 à c0b1c7e (second tour, après « fix first » à 250c72f). Angle de vérification : solide (les trois conditions de la règle d'acceptation relues contre la sortie d'agf-method 0.14.0, les affirmations sur le code et les phrases citées d'adr-015 et d'adr-016 exactes). Angle adversaire : correcte (réserves faibles restantes : un paquet remplacé sur place, une réécriture de même taille avec la date de modification rétablie, et les changements de la 0.13.0 autres que kpi qu'un contrôle de forme ne voit pas). Aucune dimension mince ou cassée, aucun constat élevé ou critique, il ne reste que des constats faibles. Verdict du reviewer, consigné par l'exécution headless depuis la revue R03a.

Origine : architecture · answered · 2026-11-11 · reviewer · r1
- **q49** · 2026-11-11 · answered · La revue de vérification d'adr-031 n'est faite qu'en partie : les littéraux du back end (allowlist, ensembles de types, motifs, expression de clé) sont relus dans agf-studio-back à 2716e14, mais ce qui touche la méthode (rupture de la 0.13.0, absence de changement de contrat à la 0.14.0, règle de stabilité `"version": 1`) vient des mesures de la coordination sur les étiquettes v0.13.0 et v0.14.0, non relues par cette exécution, et le web n'a pas servi. Le relecteur indépendant relit ces trois faits dans le dépôt de la méthode avant l'acceptation.
  - Posée par : exécution headless
  - Responsable : reviewer
  - Bloquante : non
  - Réponse : architecture#d123
  - Texte de la réponse : Verdict global : excellent — adr-031 est accepté : relecture indépendante R03a du 2026-11-11, à contexte neuf et en lecture seule, de adr-031 à c0b1c7e (second tour, après « fix first » à 250c72f). Angle de vérification : solide (les trois conditions de la règle d'acceptation relues contre la sortie d'agf-method 0.14.0, les affirmations sur le code et les phrases citées d'adr-015 et d'adr-016 exactes). Angle adversaire : correcte (réserves faibles restantes : un paquet remplacé sur place, une réécriture de même taille avec la date de modification rétablie, et les changements de la 0.13.0 autres que kpi qu'un contrôle de forme ne voit pas). Aucune dimension mince ou cassée, aucun constat élevé ou critique, il ne reste que des constats faibles. Verdict du reviewer, consigné par l'exécution headless depuis la revue R03a.

Origine : architecture · answered · 2026-11-18 · product owner d'agf-studio · r1
- **q45** · 2026-11-01 · answered · Comment l'architecture gère-t-elle le caractère éphémère des pods Kubernetes ? Deux points à régler : (1) le pod de session perd son clone frais du vault, le clone de chaque repository de code et sa branche non poussée à chaque redémarrage ou éviction (adr-024 : branche poussée et branche `wip`, reprise `resume`) ; le coût du clonage à chaque création de pod (temps, bande passante GitLab, jeton de lecture) et la perte d'un tour en cours restent à mesurer ; (2) le pod du back end lui-même est éphémère : son clone de lecture du vault par espace (volume EBS d'un seul nœud, adr-023) doit se reconstruire seul au redémarrage, et les verrous et opérations durables (adr-024) ne doivent dépendre d'aucun état du pod. À décider : ce qui est persisté ailleurs que dans le pod, ce qui se reconstruit, et le délai de reprise acceptable pour l'utilisateur.
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Réponse partielle : adr-030
  - Réponse : architecture#d125
  - Texte de la réponse : Sur le profil partagé (EKS), les clones de lecture du vault et les clones des repositories de code liés de tous les espaces (adr-023, adr-022) sont jetables : ils vivent dans un volume `emptyDir` sur le disque du nœud, monté dans le seul conteneur du back end, et sont refaits depuis GitLab à chaque création du pod du back end, comme adr-023 le fait au démarrage pour un clone manquant ; aucun volume persistant ni stockage hors du pod ne les garde. Le pod du back end est prêt sans attendre les clones : chaque espace répond `503` `vault-cloning` avec `Retry-After` tant que son clone n'est pas complet (adr-025), sans retarder les autres, et un repository de code n'est montré lié qu'avec un clone complet (adr-023). Rien d'autre n'est gardé sur ce volume : verrous et opérations durables restent dans MongoDB (adr-018, adr-028). Cette décision applique adr-030 (« le clone de lecture n'exige plus de volume durable ») et tient lieu, sur ce seul point, du volume EBS d'adr-025 et du volume des clones de code laissé à décider par adr-023, sans modifier ces adr. Aucun délai de reprise n'est fixé : le temps de reclonage est mesuré à l'essai sur EKS.

Origine : architecture · answered · 2026-11-19 · Architect · r1
- **q43** · 2026-10-31 · answered · Comment le contrôle d'adr-024 tourne-t-il sous un autre utilisateur système que l'auxiliaire git sur EKS, comme adr-024 l'exige ? Sous le profil Pod Security restricted (toutes capacités retirées, pas d'escalade de privilège), un processus ne peut pas changer d'utilisateur : une unité lancerait le contrôle sous l'utilisateur de l'auxiliaire, qui lit le montage des secrets. adr-025 le règle sur le poste par un conteneur de contrôle éphémère sur un volume check/ ; sur EKS, pistes [hypothèse] : un conteneur de contrôle dans le pod, ou un Job éphémère, sans secret ni réseau, sur les arbres extraits par l'auxiliaire. Relevé par la troisième revue d'adr-025 (architecture#d57).
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Réponse : adr-032
  - Texte de la réponse : Sur EKS, les pods de session et de contrôle sont des Jobs, le contrôle reçoit ses arbres de l'auxiliaire, la sortie passe par un proxy du namespace sous des NetworkPolicy posées par Flux, et les liens du back end vers le pod sont authentifiés et chiffrés

Origine : architecture · answered · 2026-11-24 · - · r1
- **q51** · 2026-11-19 · answered · Le compte de service `admin` sous lequel tournent les Kustomizations d'agf-iac-flux-apps peut-il poser une NetworkPolicy dans `agf`, et le CNI du cluster les applique-t-il (VPC CNI avec `enableNetworkPolicy`, Calico ou Cilium) ? adr-032 n'autorise aucun pod de session sur EKS avant ces deux preuves : une NetworkPolicy de refus sur une étiquette d'essai, posée par Flux, puis une sonde qui la voit bloquer.
  - Posée par : Architect
  - Responsable : product owner d'agf-studio
  - Bloquante : oui
  - Réponse : architecture#d131
  - Texte de la réponse : q51 et q52 : non. Le compte de service `admin` de `agf`, sous lequel tournent toutes les Kustomizations de Flux, ne peut poser ni NetworkPolicy (`networking.k8s.io`, Calico, `ApplicationNetworkPolicy` d'AWS) ni Policy Kyverno d'aucune sorte (`Policy`, `NamespacedValidatingPolicy`, `PolicyException`) ; son Role `admin` est généré et protégé par la plateforme (`auto-ns-rolebinding-admin`), qui pose elle-même les NetworkPolicy du namespace (`auto-ns-networkpolicy-*`). L'application par le CNI n'est donc pas à prouver pour agf-studio. Les préalables d'adr-032 tombent ; adr-033 (exception du POC) les remplace.

Origine : architecture · answered · 2026-11-24 · - · r1
- **q52** · 2026-11-19 · answered · Le compte de service `admin` de Flux peut-il poser une Policy Kyverno dans `agf`, et Kyverno l'applique-t-il aux Jobs que crée le compte de service du back end ? adr-032 n'autorise aucun pod de session sur EKS sans cette garde : compte de session ou de contrôle seulement, sans jeton monté, secrets `conv-*` ou `check-*`, images d'agf-studio, commande non remplacée. Preuve : la Policy posée par Flux, puis un Job d'essai qui nomme un autre compte de service refusé à l'admission.
  - Posée par : Architect
  - Responsable : product owner d'agf-studio
  - Bloquante : oui
  - Réponse : architecture#d131
  - Texte de la réponse : q51 et q52 : non. Le compte de service `admin` de `agf`, sous lequel tournent toutes les Kustomizations de Flux, ne peut poser ni NetworkPolicy (`networking.k8s.io`, Calico, `ApplicationNetworkPolicy` d'AWS) ni Policy Kyverno d'aucune sorte (`Policy`, `NamespacedValidatingPolicy`, `PolicyException`) ; son Role `admin` est généré et protégé par la plateforme (`auto-ns-rolebinding-admin`), qui pose elle-même les NetworkPolicy du namespace (`auto-ns-networkpolicy-*`). L'application par le CNI n'est donc pas à prouver pour agf-studio. Les préalables d'adr-032 tombent ; adr-033 (exception du POC) les remplace.

Origine : architecture · corrected · 2026-11-25 · - · r1
- **q53** · 2026-11-25 · open · Dans le profil local sur kind (adr-035), comment le back end atteint-il l'API du cluster depuis son conteneur, et comment le Job de session reçoit-il les secrets, le contrôle avant fusion et les volumes sans la socket du moteur ? [hypothèse] : mêmes gabarits que sur EKS (secrets Kubernetes, Job de contrôle), kubeconfig du compte de service limité au namespace de sessions.
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non

Origine : architecture · answered · 2026-11-25 · - · r2
- **q53** · 2026-11-25 · answered · Dans le profil local sur kind (adr-035), par quel chemin unique le back end, dans son conteneur, joint-il l'API du cluster et les ports des pods de session (kubeconfig à jeton de compte de service limité, réseau Docker de kind, port-forward, NodePort), avec quels droits, et quelles versions de kind et d'image de nœud Kubernetes épingler ? [hypothèse] : secrets, contrôle avant fusion et volumes suivent les gabarits d'adr-033 sans variante du poste.
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - Réponse : architecture#d148
  - Texte de la réponse : Réponse à architecture#q53 : sur le poste, le conteneur du back end est rattaché au réseau Docker de kind et joint l'API du cluster par un kubeconfig interne à jeton de compte de service limité, et les IP des pods de session directement ; ni port-forward, ni NodePort, ni port publié sur l'hôte. Écrit dans adr-035.
