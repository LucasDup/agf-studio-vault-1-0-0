#!/usr/bin/env python3
"""Product-first home variant (review note § 8.4.1), switchable; every replacement asserted unique."""
p = '~/dev/agentic-factory/sandbox/agf-studio-vault/inbox/maquette/index.html'
s = open(p, encoding='utf-8').read()
n0 = len(s)

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'expected {count}, found {n}: {old[:100]!r}'
    s = s.replace(old, new)

# ------------------------------------------------------------------ CSS
rep(".footnote { margin-top: var(--space-md); font-size: 12px; color: var(--ink-muted); }",
    """.footnote { margin-top: var(--space-md); font-size: 12px; color: var(--ink-muted); }
/* 8.4.1 · variante d'accueil « produit d'abord » : reprises, puis saisie, puis le produit en chiffres */
.hv-kicker { display: flex; justify-content: space-between; align-items: baseline; gap: var(--space-md); margin-bottom: var(--space-sm); }
.hv-kicker .switch { font: 500 12px/1.3 var(--font-mono); text-transform: uppercase; letter-spacing: .04em; color: var(--ink-muted); text-decoration: underline dotted; text-underline-offset: 3px; }
.hv-kicker .switch:hover { color: var(--ink); }
.v-produit .greet { margin-bottom: var(--space-md); }
.rep { list-style: none; margin: 0 0 var(--space-lg); padding: 0; border-top: 1px solid var(--line); }
.rep li { display: grid; grid-template-columns: 16px minmax(0, 1fr) auto; gap: 2px var(--space-md); align-items: center; padding: 12px 0; border-bottom: 1px solid var(--line); }
.rep .st { justify-self: center; }
.rep .rs { font-size: 16px; line-height: 1.4; }
.rep .rs b { font-weight: 600; }
.rep .rm { grid-column: 2; font-size: 13px; color: var(--ink-muted); }
.rep .btn { grid-column: 3; grid-row: 1 / span 2; justify-self: end; }
.rep .empty { grid-template-columns: 1fr; color: var(--ink-muted); }
.v-produit .composer textarea { min-height: 28px; font-size: 16px; }
.v-produit #chips { display: none; }
.prod { margin-top: var(--space-xl); }
.prod-row { display: grid; grid-template-columns: minmax(180px, 1fr) 2fr; gap: var(--space-lg); align-items: start; }
.kpi .value { font: 500 40px/1 var(--font-mono); margin: 6px 0 4px; }
.kpi .delta { font-size: 13px; color: var(--ink-muted); }
.sb-l { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 6px; }
.sb-l .label + .label { color: var(--ink); }
.sb { display: flex; height: 10px; gap: 2px; margin-bottom: 6px; }
.sb i { display: block; height: 100%; min-width: 2px; }
.sb .done, .sb .validated { background: var(--ink); } .sb .in-progress { background: var(--navy); } .sb .ready { background: var(--navy-tint); } .sb .draft { background: var(--line); } .sb .blocked { background: var(--red); }
.sb-legend { display: flex; flex-wrap: wrap; gap: 2px 14px; margin: 0 0 14px; font: 500 12px/1.8 var(--font-mono); color: var(--ink-muted); }
.sb-legend i { display: inline-block; width: 8px; height: 8px; margin-right: 6px; vertical-align: 0; }
.sb-legend b { color: var(--ink); font-weight: 500; }
@media (max-width: 700px) { .prod-row { grid-template-columns: 1fr; } .rep .btn { grid-row: auto; grid-column: 2; justify-self: start; } }""")

# ------------------------------------------------------------------ HTML
rep('        <div id="home-state"></div>\n        <h1 class="greet" id="greet">Quelle est la suite, Lucas ?</h1>',
    '        <div id="home-state"></div>\n        <div id="home-v"></div>\n        <h1 class="greet" id="greet">Quelle est la suite, Lucas ?</h1>')
rep('        <div class="chips" id="chips"></div>\n',
    '        <div class="chips" id="chips"></div>\n        <div id="home-p"></div>\n')

# ------------------------------------------------------------------ JS: variant state, rendering, switch
rep("function renderChips() {\n  const chips = [];",
    """/* 8.4.1 · accueil « produit d'abord » : ce qui attend le product owner, calculé depuis les conversations et le vault */
S.homeV = store.get('homeV', 'produit');
function resumptions() {
  const out = [], V = window.VAULT;
  CONVERSATIONS.filter((c) => stOf(c) === 'a-relire').forEach((c) => { const n = c.changes.length; out.push({ st: 'ready', s: `<b>${n} changement${n > 1 ? 's' : ''}</b> attend${n > 1 ? 'ent' : ''} votre relecture`, m: `${esc(c.t)} · ${c.when}`, act: 'rep-review', id: c.id, label: 'Relire' }); });
  CONVERSATIONS.filter((c) => stOf(c) === 'a-publier').forEach((c) => { const n = c.commits.length; out.push({ st: 'pub', s: `<b>${n} commit${n > 1 ? 's' : ''}</b> à publier sur main`, m: `${esc(c.t)} · ${c.when}`, act: 'rep-conv', id: c.id, label: 'Ouvrir' }); });
  const feats = (V && V.features) || [];
  feats.forEach((f) => f.c.filter((x) => x.s === 'blocked').forEach((x) => out.push({ st: 'blocked', s: `${refHtml(x.k)} est <b>bloquée</b>`, m: `${esc(x.t)} · ${esc(f.t)}`, act: 'rep-art', k: x.k, label: 'Ouvrir' })));
  const last = CONVERSATIONS.find((c) => !['a-relire', 'a-publier'].includes(stOf(c)) && c.state !== 'publiee');
  if (last) out.push({ st: 'active', s: `Reprendre <b>${esc(last.t)}</b>`, m: `conversation en cours · ${last.when}`, act: 'rep-conv', id: last.id, label: 'Reprendre' });
  const inConv = new Set(CONVERSATIONS.map((c) => c.ctx).filter(Boolean));
  feats.filter((f) => f.s === 'ready' && f.c.length && !f.c.some((x) => x.s === 'done') && !inConv.has(f.k)).slice(0, 1)
    .forEach((f) => out.push({ st: 'ready', s: `${refHtml(f.k)} est <b>prête</b>, sans conversation`, m: `${esc(f.t)} · ${f.c.length} stor${f.c.length > 1 ? 'ies' : 'y'}`, act: 'rep-ask', text: `Lançons ${f.k} : quelle est la première story ?`, label: 'Lancer' }));
  feats.filter((f) => f.s === 'in-progress' && f.c.length && f.c.every((x) => x.s === 'done')).slice(0, 1)
    .forEach((f) => out.push({ st: 'done', s: `${refHtml(f.k)} a <b>toutes ses stories terminées</b>`, m: `${esc(f.t)} · ${f.c.length}/${f.c.length} · à passer à validated`, act: 'rep-ask', text: `Passe ${f.k} à validated : ses ${f.c.length} stories sont terminées.`, label: 'Clore' }));
  return out.slice(0, 5);
}
const SB_ORDER = [['done', 'terminées'], ['validated', 'validées'], ['in-progress', 'en cours'], ['ready', 'prêtes'], ['blocked', 'bloquées'], ['draft', 'brouillons']];
function stackBar(label, items) {
  const counts = {}; items.forEach((x) => { counts[x.s] = (counts[x.s] || 0) + 1; });
  const total = items.length, seg = SB_ORDER.filter(([k]) => counts[k]);
  return `<div class="sb-l"><span class="label">${label}</span><span class="label">${total}</span></div>
    <div class="sb" role="img" aria-label="${label} : ${seg.map(([k, t]) => `${counts[k]} ${t}`).join(', ')}">${seg.map(([k]) => `<i class="${k}" style="flex:${counts[k]}"></i>`).join('')}</div>
    <div class="sb-legend" aria-hidden="true">${seg.map(([k, t]) => `<span><i class="${k}"></i><b>${counts[k]}</b> ${t}</span>`).join('')}</div>`;
}
function renderHome() {
  const prod = S.homeV === 'produit' && !(S.demo && (S.demo.empty || S.demo.broken));
  home.classList.toggle('v-produit', prod);
  const sw = (to, text) => `<button type="button" class="switch" data-act="home-v" data-v="${to}">${text}</button>`;
  const date = new Date().toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' });
  $('#greet').hidden = prod;
  $('#home-input').placeholder = prod ? 'Ou demandez autre chose au super agent, ou citez un artefact (ftr-011, cap-navigation…)' : 'Décrivez ce que vous voulez faire, ou citez un artefact (ftr-011, cap-navigation…)';
  if (!prod) {
    $('#home-v').innerHTML = S.demo && (S.demo.empty || S.demo.broken) ? '' : `<div class="hv-kicker"><span class="label">Variante · conversation d'abord</span>${sw('produit', 'Voir « produit d’abord »')}</div>`;
    $('#home-p').innerHTML = '';
    return;
  }
  const rows = resumptions(), n = rows.length;
  const btn = (r, i) => `<button class="btn${i === 0 ? ' primary' : ''}" data-act="${r.act}"${r.id ? ` data-conv-id="${r.id}"` : ''}${r.k ? ` data-k="${r.k}"` : ''}${r.text ? ` data-text="${esc(r.text)}"` : ''}>${r.label}</button>`;
  $('#home-v').innerHTML = `<div class="hv-kicker"><span class="label">${date} · agf-studio</span>${sw('conv', 'Voir « conversation d’abord »')}</div>
    <h1 class="greet">${n ? `${n} chose${n > 1 ? 's' : ''} vous attend${n > 1 ? 'ent' : ''}` : 'Rien n’attend votre décision'}</h1>
    <ul class="rep" aria-label="Reprises">${n ? rows.map((r, i) => `<li>${dot(r.st === 'pub' ? 'pub' : r.st)}<span class="rs">${r.s}</span><span class="rm">${r.m}</span>${btn(r, i)}</li>`).join('') : '<li class="empty">Aucune relecture, publication ou blocage en attente. Lancez une conversation ci-dessous.</li>'}</ul>`;
  const V = window.VAULT, feats = (V && V.features) || [], stories = feats.flatMap((f) => f.c);
  const ready = feats.filter((f) => f.s === 'ready').length, validated = feats.filter((f) => f.s === 'validated').length, know = +($('#cnt-know') && $('#cnt-know').textContent) || 0;
  $('#home-p').innerHTML = `<section class="prod" aria-labelledby="p-title"><h2 class="act-title" id="p-title">Le produit</h2>
    <p class="act-period">${feats.length} features · ${stories.length} stories · ${nf.format(know)} artefacts de connaissance</p>
    <div class="prod-row"><div class="kpi"><div class="label">Features prêtes à livrer</div><div class="value">${ready}</div><div class="delta">sur ${feats.length} · ${validated} validée${validated > 1 ? 's' : ''}</div></div>
    <div>${stackBar('Features', feats)}${stackBar('Stories', stories)}</div></div></section>`;
}
function renderChips() {
  renderHome();
  const chips = [];""")

# dot() must accept the raw families used above (ready/active/done/blocked/pub) : FAMILY maps statuses to families; pass through when already a family
rep("const dot = (st) => `<span class=\"st ${FAMILY[st] || 'todo'}\" role=\"img\" aria-label=\"Statut : ${st || 'inconnu'}\" title=\"${st}\"></span>`;",
    "const dot = (st) => `<span class=\"st ${FAMILY[st] || (['ready', 'active', 'done', 'blocked', 'pub', 'retired', 'todo'].includes(st) ? st : 'todo')}\" role=\"img\" aria-label=\"Statut : ${st || 'inconnu'}\" title=\"${st}\"></span>`;")

# click handlers for the resumption rows and the switch
rep("  if (act === 'to-bottom') { S.stick = true; pin(); return; }",
    """  if (act === 'to-bottom') { S.stick = true; pin(); return; }
  if (act === 'home-v') { S.homeV = b.dataset.v === 'produit' ? 'produit' : 'conv'; store.set('homeV', S.homeV); renderHome(); return; }
  if (act === 'rep-review' && cc) { loadConv(cc.id); openSpecial('@review:' + cc.id); return; }
  if (act === 'rep-conv' && cc) { loadConv(cc.id); focusAfter('#chat-input', chat); return; }
  if (act === 'rep-art') { openArt(b.dataset.k); return; }
  if (act === 'rep-ask') { askDraft(b.dataset.text); return; }""")

# demo menu entries for the two home variants
rep("['methodBroken', 'Méthode illisible'], ['reset', 'Tout rétab",
    "['methodBroken', 'Méthode illisible'], ['homeProd', 'Accueil : produit d’abord'], ['homeConv', 'Accueil : conversation d’abord'], ['reset', 'Tout rétab")
rep("  if (k === 'broken') { S.demo.broken = true; S.art = false; S.chat = false; S.mobile = 'home'; renderSpace(); layout(); return; }",
    "  if (k === 'homeProd' || k === 'homeConv') { S.homeV = k === 'homeProd' ? 'produit' : 'conv'; store.set('homeV', S.homeV); S.art = false; S.chat = false; S.mobile = 'home'; renderChips(); layout(); return; }\n  if (k === 'broken') { S.demo.broken = true; S.art = false; S.chat = false; S.mobile = 'home'; renderSpace(); layout(); return; }")

# askDraft: focus after the pane transition rather than a timer (8.1.7, missed in the first pass)
rep("  setTimeout(() => { t.focus(); t.setSelectionRange(t.value.length, t.value.length); }, 300);\n  hint('Brouillon préparé, rien n’est envoyé');\n}",
    "  focusAfter('#chat-input', chat); setTimeout(() => t.setSelectionRange(t.value.length, t.value.length), dur() + 90);\n  hint('Brouillon préparé, rien n’est envoyé');\n}")

open(p, 'w', encoding='utf-8').write(s)
print('ok', n0, '->', len(s))
