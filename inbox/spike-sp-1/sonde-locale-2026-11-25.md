# SP-1 · Sonde locale : Copilot CLI derrière un proxy du pod · 2026-11-25

Sonde conduite avec le product owner d'agf-studio le 2026-11-25 sur son poste de la banque (Docker Desktop, noyau `7.0.14-linuxkit` aarch64), avant l'essai SP-1 sur EKS (`adr-033`, préalable 3). Elle répond à la condition d'arrêt d'`adr-033` : « si le CLI exige `api.github.com` ». Les faits sont `[observé]` sauf mention contraire. Le jeton est un jeton à grain fin du compte d'essai, passé par son nom (`-e COPILOT_GITHUB_TOKEN`), jamais affiché ni écrit.

## 1. La question

Copilot CLI 1.0.102, sans DNS et sans autre route que le proxy du pod, joue-t-il un tour d'agent avec la seule liste du CLI d'`adr-033` (`*.business.githubcopilot.com`, `*.enterprise.githubcopilot.com`, `copilot-proxy.githubusercontent.com`) ? Sinon, quels noms et quels appels lui faut-il ?

## 2. Résultat

Non avec la liste d'`adr-033` : le CLI ne s'authentifie pas sans `api.github.com`. Oui avec `api.github.com` restreint, par un proxy qui déchiffre ce seul nom, à quatre `GET` sans corps : un tour du super agent aboutit (lecture, une commande `agf-method`, une écriture), sans aucun autre nom ni DNS.

## 3. Montage

- Un réseau Docker `--internal` (aucune route vers l'extérieur) et `--dns 192.0.2.1` : vérifié, `curl https://github.com` échoue et `getent hosts github.com` ne résout rien.
- Un conteneur de sortie (image de session, son Python 3.14) sur ce réseau et sur un réseau ouvert : un proxy `CONNECT` sur le port 24100, la liste vérifiée sur le nom avant toute résolution, adresse IP littérale refusée, chaque demande journalisée (annexe).
- Le conteneur du CLI, image `agf-studio-session:cli1.0.102-method0.14.0-continuity1`, avec `HTTPS_PROXY=http://10.231.0.10:24100` (une adresse, sans résolution), `COPILOT_AUTO_UPDATE=false` et `--no-auto-update`.
- Propre au poste : Netskope déchiffre le TLS sortant (certificat de `*.github.com` émis par `ca.bpifrance.goskope.com`) ; son autorité est ajoutée à la confiance du CLI et du proxy pour la sonde seulement. Sur EKS, les certificats publics de GitHub sont vus sans intermédiaire (`adr-032`, sonde du 2026-11-19).
- Passes C à G : le proxy déchiffre le seul `api.github.com` avec une autorité créée pour la sonde (`CN=sp1-local-pod-ca`), donnée au CLI par `SSL_CERT_FILE` seul, journalise méthode, chemin, clés de la requête (pas les valeurs) et taille du corps, puis renvoie la requête en TLS vérifié vers GitHub, une requête par connexion.

## 4. Passes

| Passe | Ce que le proxy admet | Invite | Résultat |
|---|---|---|---|
| A | liste d'`adr-033` | `pong` | échec : `Authentication token found but could not be validated` ; 47 demandes vers `api.github.com:443` refusées |
| B | A + `api.github.com` par nom | `pong` | tour abouti, sortie 0 |
| C | B, `api.github.com` déchiffré, tout chemin admis | `pong` | tour abouti : le CLI accepte l'autorité du proxy par `SSL_CERT_FILE` |
| D | A + les quatre `GET` de la section 5 | `pong` | tour abouti |
| E | A + `copilot_internal/user` et `managed_settings` seuls | `pong` | tour abouti ; `team_customizations` refusé 7 fois, `mcp_registry` une fois |
| F | D sans `telemetry.business.githubcopilot.com` | `pong` | tour abouti ; 6 demandes de télémétrie refusées |
| G | D | super agent sur une copie du vault (`ac6b19e`), règle headless du back end, politique d'`adr-020` (`shell(agf-method:*)`, `shell(uv:*)`, `write`) : « Quel est l'état du vault ? … écris dans inbox/sonde-sp1.md un résumé » | tour abouti en 12 s : `agf-method setup status` lancé, fichier écrit, réponse donnée ; modèle `claude-sonnet-5.5` |

Avant la passe B, le jeton d'essai alors en place était refusé par GitHub lui-même (`401 Bad credentials`, aussi en direct depuis le poste) ; les passes B à G sont jouées avec un jeton valide (`GET /copilot_internal/user` → 200 en direct).

## 5. Ce que le CLI demande

Noms joints (passes B à G) : `api.github.com`, `api.business.githubcopilot.com` (3 connexions par tour), `telemetry.business.githubcopilot.com` (3 à 5). Jamais `copilot-proxy.githubusercontent.com`, ni un nom `enterprise` : le compte d'essai est servi par les points `business`.

Appels à `api.github.com`, tous des `GET` sans corps (passes C, D, G, identiques) :

| Appel | Clés de requête | Nécessaire au tour | Ce que c'est `[hypothèse]` |
|---|---|---|---|
| `/copilot_internal/user` | aucune | oui (passe A) | validation du jeton |
| `/copilot_internal/managed_settings` | `client_id`, `client_version`, `copilot_runtime_version` | non (passe E le garde) | réglages gérés par l'organisation |
| `/copilot_internal/team_customizations` | aucune | non (passe E) | personnalisations de l'organisation |
| `/copilot/mcp_registry` | aucune | non (passe E) | registre MCP de l'organisation |
| `/repos/github/copilot-cli/releases` | `per_page` | non : refusé aux passes D à G, une erreur journalisée, sans effet | recherche de mise à jour, malgré `COPILOT_AUTO_UPDATE=false` et `--no-auto-update` |

## 6. Constats

- **S1, `api.github.com` est exigé.** Le CLI valide le jeton par `GET https://api.github.com/copilot_internal/user` avant tout tour ; sans ce nom, il refuse de démarrer. C'est la condition d'arrêt d'`adr-033` : la question revient au product owner.
- **S2, un filtre par appel tient.** Avec `api.github.com` déchiffré dans le pod et restreint à quatre `GET` sans corps, la requête admise sur le seul `managed_settings`, un tour réel du super agent aboutit. Le CLI fait confiance à une autorité donnée par `SSL_CERT_FILE` ; son client HTTP accepte `http/1.1` seul en ALPN.
- **S3, le serveur MCP GitHub intégré passe par un nom de Copilot.** À la passe G, le CLI connecte `github-mcp-server` et offre à l'agent 18 outils GitHub, tous de lecture (`search_code`, `get_file_contents`, `search_repositories`, `list_issues`, `get_job_logs`, `actions_list`…). Le proxy ne voit aucun nom de plus : ce trafic passe dans le tunnel de `api.business.githubcopilot.com`. L'agent peut donc lire sur github.com tout ce que le jeton de l'utilisateur permet, dépôts publics compris, ce que ni la liste de noms ni le filtre par appel ne bornent. `SessionConfigFactory` (agf-studio-back) ne désactive pas les serveurs MCP intégrés ; le CLI offre `--disable-builtin-mcps`.
- **S4, la télémétrie est facultative** pour le tour (passe F).
- **S5, points `business`.** Le compte d'essai est servi par `api.business.githubcopilot.com` ; l'entreprise détient des licences Enterprise (`ftr-002#d35`), dont les points peuvent être `enterprise` `[hypothèse]`.

## 7. Limites

Une seule version du CLI (1.0.102) : chaque montée de version rejoue cette sonde. Un poste derrière Netskope, pas EKS : l'essai SP-1 rejoue les passes D et G avec l'autorité du pod. Le tour G n'a pas exercé de clone ni d'outil MCP : la liste vaut pour ce qui a été joué. Le sens de `managed_settings`, `team_customizations` et `mcp_registry` est déduit de leur nom.

## 8. Ce que ça demande

- Une décision du product owner sur S1 : `api.github.com` admis, restreint à des appels précis (choix annoncé le 2026-11-25 `[déclaré]`), et un adr qui remplace, dans `adr-033`, « sans déchiffrer le TLS » pour ce seul nom : l'autorité du pod, ses clés dans le seul conteneur de sortie, la liste des appels et sa revue à chaque version du CLI.
- Sur S3 : les serveurs MCP intégrés désactivés dans la configuration de session du back end, sinon la règle « aucune destination GitHub hors de Copilot » ne tient pas.
- La liste du CLI de la ConfigMap de sortie revue : `copilot-proxy.githubusercontent.com` jamais joint ; la télémétrie à décider.

## Annexe : le proxy de la sonde

Premier jet du point d'entrée `egress`, pour la sonde seulement (ni confinement, ni configuration versionnée, ni tests).

```python
"""Local SP-1 probe, pass with inspection: CONNECT proxy, name allowlist; for INSPECT hosts, TLS is
terminated with a local CA, each request's method and path is logged (and checked against PATHS when
set), then sent upstream over verified TLS with one request per connection."""
import asyncio, ipaddress, json, os, ssl, time

ALLOW = [a.strip().lower() for a in os.environ.get("ALLOW", "").split(",") if a.strip()]
INSPECT = {a.strip().lower() for a in os.environ.get("INSPECT", "").split(",") if a.strip()}
PATHS = [p.strip() for p in os.environ.get("PATHS", "").split(",") if p.strip()]  # "GET /x" or "GET /x/*"
PORT = int(os.environ.get("PORT", "24100"))

server_ctx = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
server_ctx.load_cert_chain("/tmp/pki/leaf.pem", "/tmp/pki/leaf.key")
server_ctx.set_alpn_protocols(["http/1.1"])
upstream_ctx = ssl.create_default_context(cafile=os.environ.get("UPSTREAM_CAFILE"))
upstream_ctx.set_alpn_protocols(["http/1.1"])


def allowed(host):
    for rule in ALLOW:
        if rule.startswith("*.") and host.endswith(rule[1:]) and host != rule[2:]:
            return True
        if host == rule:
            return True
    return False


def path_allowed(method, path, query):
    """A rule is "METHOD /path", "METHOD /prefix/*", or ends with "?" to admit a query string."""
    for rule in PATHS or ["GET /*?"]:
        m, _, p = rule.partition(" ")
        q_ok = p.endswith("?")
        p = p.rstrip("?")
        if m == method and (path == p or (p.endswith("/*") and path.startswith(p[:-1]))) and (q_ok or not query):
            return True
    return False


def log(**kw):
    print(json.dumps({"t": round(time.time(), 3), **kw}), flush=True)


async def pipe(r, w):
    try:
        while data := await r.read(65536):
            w.write(data)
            await w.drain()
    except Exception:
        pass
    finally:
        try:
            w.close()
        except Exception:
            pass


async def inspect(host, cr, cw):
    await cw.start_tls(server_ctx)
    head = await asyncio.wait_for(cr.readuntil(b"\r\n\r\n"), 30)
    lines = head.decode("latin-1").split("\r\n")
    method, target, version = lines[0].split(" ", 2)
    path, _, query = target.partition("?")
    headers = [l for l in lines[1:] if l and not l.lower().startswith(("connection:", "proxy-connection:"))]
    length = next((int(l.split(":", 1)[1]) for l in headers if l.lower().startswith("content-length:")), 0)
    ok = path_allowed(method, path, query) and length == 0
    log(verdict="allowed" if ok else "refused", host=host, method=method, path=path,
        query=sorted({kv.split("=", 1)[0] for kv in query.split("&") if kv}), body=length, ua=next((l.split(":", 1)[1].strip()[:60] for l in headers if l.lower().startswith("user-agent:")), ""))
    if not ok:
        cw.write(b"HTTP/1.1 403 Forbidden\r\nContent-Length: 0\r\nConnection: close\r\n\r\n"); await cw.drain(); cw.close(); return
    ur, uw = await asyncio.open_connection(host + ".", 443, ssl=upstream_ctx, server_hostname=host)
    uw.write(("\r\n".join([lines[0], *headers, "Connection: close", "", ""])).encode("latin-1"))
    if length:
        uw.write(await cr.readexactly(length))
    await uw.drain()
    await pipe(ur, cw)
    uw.close()


async def handle(cr, cw):
    try:
        head = await asyncio.wait_for(cr.readuntil(b"\r\n\r\n"), 15)
    except Exception:
        cw.close(); return
    line = head.split(b"\r\n", 1)[0].decode("latin-1")
    parts = line.split()
    if len(parts) != 3 or parts[0] != "CONNECT":
        log(verdict="refused", reason="not-connect", line=line[:200])
        cw.write(b"HTTP/1.1 405 Method Not Allowed\r\n\r\n"); await cw.drain(); cw.close(); return
    host, _, port = parts[1].rpartition(":")
    host = host.strip("[]").lower().rstrip(".")
    try:
        ipaddress.ip_address(host); literal = True
    except ValueError:
        literal = False
    if port != "443" or literal or not allowed(host):
        log(verdict="refused", reason="port" if port != "443" else "ip-literal" if literal else "name", target=parts[1])
        cw.write(b"HTTP/1.1 403 Forbidden\r\n\r\n"); await cw.drain(); cw.close(); return
    if host in INSPECT:
        cw.write(b"HTTP/1.1 200 Connection Established\r\n\r\n"); await cw.drain()
        try:
            await inspect(host, cr, cw)
        except Exception as e:
            log(verdict="inspect-error", host=host, error=f"{type(e).__name__}: {e}"[:200])
            cw.close()
        return
    try:
        ur, uw = await asyncio.wait_for(asyncio.open_connection(host + ".", 443), 15)
    except Exception as e:
        log(verdict="upstream-failed", target=parts[1], error=type(e).__name__)
        cw.write(b"HTTP/1.1 502 Bad Gateway\r\n\r\n"); await cw.drain(); cw.close(); return
    log(verdict="allowed", target=parts[1])
    cw.write(b"HTTP/1.1 200 Connection Established\r\n\r\n"); await cw.drain()
    await asyncio.gather(pipe(cr, uw), pipe(ur, cw))


async def main():
    server = await asyncio.start_server(handle, "0.0.0.0", PORT)
    log(event="listening", port=PORT, allow=ALLOW, inspect=sorted(INSPECT), paths=PATHS)
    async with server:
        await server.serve_forever()

asyncio.run(main())
```
