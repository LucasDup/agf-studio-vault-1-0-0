#!/usr/bin/env python3
"""8.9.3 · menu latéral « à la Claude » (essai réversible) : actions de l'outil en tête, arbre Connaissance / Livraison / Conversations,
filtre par section, recherche au premier plan (⌘K), ⌘N nouvelle conversation.
Rejouer : cp variantes/index.avant-8.9.3.html index.html && python3 variantes/menu-a-la-claude-8.9.3.patch.py
Revenir en arrière : cp variantes/index.avant-8.9.3.html index.html"""
import os, sys
p = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'index.html')
s = open(p, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'expected {count}, found {n}: {old[:100]!r}'
    s = s.replace(old, new)

def splice(start, end, new):
    global s
    assert s.count(start) == 1, start[:80]
    i = s.index(start); j = s.index(end, i)
    s = s[:i] + new + s[j:]

# ------------------------------------------------------------------ CSS
rep(".sec-head .cnt, .grp .cnt { font: 400 12px/1 var(--font-mono); color: var(--ink-muted); }",
    """.sec-head .cnt, .grp .cnt { font: 400 12px/1 var(--font-mono); color: var(--ink-muted); }
/* 8.9.3 · menu « à la Claude » (à l'essai) : les actions de l'outil en tête, seules lignes à icône, un filet dessous ; l'arbre dessous, sans chevron (la graisse dit ce qui se déplie) ; un filtre par section, visible quand il agit */
.acts { margin: 0 var(--space-sm); padding: 0 0 var(--space-sm); border-bottom: 1px solid var(--line); }
.acts .row .mi { margin: 0; }
.acts kbd { margin-left: auto; }
.acts .soon { margin-left: auto; font: 500 12px/1 var(--font-mono); text-transform: uppercase; color: var(--ink-muted); border: 1px dashed var(--line-strong); border-radius: var(--radius-full); padding: 3px 6px; }
.nav > .sec:first-child { margin-top: var(--space-sm); }
.sec-head .fwrap { display: inline-flex; }
.sec-filter { color: var(--ink-muted); opacity: 0; transition: opacity var(--dur); position: relative; }
.sec-head:hover .sec-filter, .sec-filter:focus-visible, .sec-filter.on, .sec-filter[aria-expanded="true"] { opacity: 1; }
.sec-filter.on { color: var(--ink); }
.sec-filter.on::after { content: ''; position: absolute; top: 3px; right: 3px; width: 6px; height: 6px; border-radius: 50%; background: var(--navy); }
.menu.fmenu { min-width: 176px; z-index: 30; padding: 4px; }
.menu.fmenu button { display: flex; align-items: center; gap: 8px; padding: 5px 8px; min-height: 26px; line-height: 1.2; }
.menu.fmenu .mt { flex: 1; } .menu.fmenu .when { margin-left: auto; font: 400 12px/1 var(--font-mono); color: var(--ink-muted); }
.menu.fmenu button[aria-checked="true"] { font-weight: 600; }
.mtabs { margin: 0 0 var(--space-md); }
/* la recherche : une boîte centrale au premier plan (⌘K), plus de champ dans le menu */
.palette { border: 1px solid var(--line-strong); border-radius: var(--radius-md); padding: 0; width: min(640px, calc(100vw - 32px)); margin: 12vh auto 0; color: var(--ink); background: var(--background); overflow: hidden; }
.palette::backdrop { background: color-mix(in srgb, var(--ink) 20%, transparent); }
.pal-in { display: flex; align-items: center; gap: var(--space-sm); padding: 0 var(--space-md); height: 52px; border-bottom: 1px solid var(--line); color: var(--ink-muted); }
.pal-in input { flex: 1; min-width: 0; border: 0; outline: 0; background: none; font: 400 16px/1 var(--font-sans); color: var(--ink); }
.pal-in input::placeholder { color: var(--ink-muted); }
.pal-list { list-style: none; margin: 0; padding: 6px; max-height: 50vh; overflow: auto; }
.pal-list .mlabel { padding: 8px 10px 4px; }
.pal-row { display: flex; align-items: center; gap: 10px; width: 100%; min-height: 36px; padding: 6px 10px; border-radius: var(--radius-sm); font-size: 14px; text-align: left; }
.pal-row:hover, .pal-row[aria-selected="true"] { background: var(--surface); }
.pal-row .rt { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.pal-row .rk, .pal-row .when { font: 400 12px/1 var(--font-mono); color: var(--ink-muted); flex: none; }
.pal-empty { padding: 14px 10px; font-size: 14px; color: var(--ink-muted); }
.pal-foot { display: flex; gap: var(--space-md); padding: 8px var(--space-md); border-top: 1px solid var(--line); font: 400 12px/1.6 var(--font-mono); color: var(--ink-muted); }""")
rep(".st.todo { border: 1.5px solid var(--line-strong); }", ".st.todo { border: 2px solid var(--line-strong); }")
rep(".grp > summary .rt { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }",
    ".grp > summary .rt { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-weight: 600; }")

# ------------------------------------------------------------------ HTML : rail, actions, sections, boîte de recherche, feuille des raccourcis
rep("""      <button class="icon-btn" data-act="side" title="Conversations" aria-label="Conversations"><svg class="icon" viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/></svg></button>
      <button class="icon-btn" data-act="side" title="Connaissance" aria-label="Connaissance"><svg class="icon" viewBox="0 0 24 24"><path d="M4 5h6a2 2 0 0 1 2 2v12a2 2 0 0 0-2-2H4zM20 5h-6a2 2 0 0 0-2 2v12a2 2 0 0 1 2-2h6z"/></svg></button>
      <button class="icon-btn" data-act="side" title="Livraison" aria-label="Livraison"><svg class="icon" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h10"/></svg></button>
""", """      <button class="icon-btn" data-act="side" title="Connaissance" aria-label="Connaissance"><svg class="icon" viewBox="0 0 24 24"><path d="M4 5h6a2 2 0 0 1 2 2v12a2 2 0 0 0-2-2H4zM20 5h-6a2 2 0 0 0-2 2v12a2 2 0 0 1 2-2h6z"/></svg></button>
      <button class="icon-btn" data-act="side" title="Livraison" aria-label="Livraison"><svg class="icon" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h10"/></svg></button>
      <button class="icon-btn" data-act="side" title="Conversations" aria-label="Conversations"><svg class="icon" viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/></svg></button>
""")

FILTER_BTN = lambda sec, what: f'<span class="menu-wrap fwrap"><button type="button" class="icon-btn mini sec-filter" data-act="filter" data-sec="{sec}" title="Filtrer {what}" aria-label="Filtrer {what}" aria-haspopup="menu" aria-expanded="false"><svg class="icon sm" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M7 12h10M10 17h4"/></svg></button><div id="fmenu-{sec}"></div></span>'
splice('      <label class="search">', '      <div class="side-foot">', f"""      <div class="acts" role="group" aria-label="Actions">
        <button class="row" data-act="new-home"><svg class="icon sm mi" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg><span class="rt">Nouvelle conversation</span><kbd>⌘N</kbd></button>
        <button class="row" data-act="palette"><svg class="icon sm mi" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/></svg><span class="rt">Rechercher</span><kbd>⌘K</kbd></button>
        <button class="row" data-act="method" data-k="agents"><svg class="icon sm mi" viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0112 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.5a4.5 4.5 0 015.5 5"/></svg><span class="rt">Vos agents</span></button>
        <button class="row" data-act="method" data-k="types"><svg class="icon sm mi" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12a8 8 0 01-14.3 4.9M4 12a8 8 0 0114.3-4.9"/><path d="M4 20v-4h4M20 4v4h-4"/></svg><span class="rt">Méthode</span></button>
        <button class="row" data-act="linked-know"><svg class="icon sm mi" viewBox="0 0 24 24" aria-hidden="true"><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.2 10.9l7.6-3.8M8.2 13.1l7.6 3.8"/></svg><span class="rt">Connaissances reliées</span></button>
      </div>
      <div id="side-state"></div>
      <nav class="nav" id="nav">
        <details class="sec" open id="sec-know">
          <summary class="sec-head"><span class="label">Connaissance</span><span class="cnt" id="cnt-know"></span>{FILTER_BTN('know', 'la connaissance')}</summary>
          <div id="know"></div>
        </details>
        <details class="sec" open id="sec-ship">
          <summary class="sec-head"><span class="label">Livraison</span><span class="cnt" id="cnt-ship"></span>{FILTER_BTN('ship', 'la livraison')}</summary>
          <div id="ship"></div>
        </details>
        <details class="sec" open id="sec-conv">
          <summary class="sec-head"><span class="label">Conversations</span><span id="conv-flag"></span><span class="cnt" id="cnt-conv"></span>{FILTER_BTN('conv', 'les conversations')}</summary>
          <div id="convs"></div>
        </details>
      </nav>
""")
rep("""<dialog class="keys" id="keys" aria-labelledby="keys-t">""", """<dialog class="palette" id="palette" aria-label="Rechercher">
  <div class="pal-in"><svg class="icon sm" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/></svg><input id="pal-q" placeholder="Rechercher un artefact ou une conversation (ftr-011, cap-navigation, roadmap…)" autocomplete="off" aria-controls="pal-list" aria-autocomplete="list"><kbd>Échap</kbd></div>
  <ul class="pal-list" id="pal-list" role="listbox" aria-label="Résultats"></ul>
  <div class="pal-foot"><span>↑ ↓ choisir</span><span>⏎ ouvrir</span></div>
</dialog>
<dialog class="keys" id="keys" aria-labelledby="keys-t">""")
rep("    <dt>⌘K</dt><dd>Rechercher un artefact</dd>\n", "    <dt>⌘K</dt><dd>Rechercher un artefact ou une conversation</dd>\n    <dt>⌘N</dt><dd>Nouvelle conversation</dd>\n")

# ------------------------------------------------------------------ JS : menus (filtres + espace), recherche au premier plan, ⌘N
rep("'.cmenu, .smenu, .dmenu, .tmenu, [data-act=\"conv-menu\"]", "'.cmenu, .smenu, .dmenu, .tmenu, .fmenu, [data-act=\"filter\"], [data-act=\"conv-menu\"]")
rep("    <hr><button role=\"menuitem\" disabled>Administration de l’espace<span class=\"soon\">bientôt</span></button></div>` : '';",
    """    <hr><button role="menuitem" disabled>Administration de l’espace<span class="soon">bientôt</span></button></div>` : '';
  ['know', 'ship', 'conv'].forEach((sec) => {
    const h = $('#fmenu-' + sec), b = document.querySelector(`.sec-filter[data-sec="${sec}"]`); if (!h || !b) return;
    const v = fval(sec), open = S.menu === 'f-' + sec;
    b.setAttribute('aria-expanded', String(open));
    h.innerHTML = open ? `<div class="menu fmenu" role="menu" aria-label="Afficher">${FILTERS[sec].map(([k, t]) => `<button role="menuitemradio" aria-checked="${k === v}" data-act="fpick" data-sec="${sec}" data-v="${k}"><span class="mt">${t}</span>${k === v ? '<span class="when">✓</span>' : ''}</button>`).join('')}</div>` : '';
    const m = h.querySelector('.fmenu');
    if (m) { const r = b.getBoundingClientRect(); Object.assign(m.style, { position: 'fixed', left: Math.max(8, r.right - 176) + 'px', right: 'auto', top: (r.bottom + 4) + 'px' }); }
  });""")
rep("  if (act === 'convs') { openSpecial('@convs'); return; }",
    """  if (act === 'convs') { openSpecial('@convs'); return; }
  if (act === 'filter') { e.preventDefault(); const w = 'f-' + b.dataset.sec; S.menu = S.menu === w ? null : w; renderSideMenus(); renderChatHead(); return; }
  if (act === 'fpick') { e.preventDefault(); S.filters[b.dataset.sec] = b.dataset.v; store.set('filters', S.filters); S.menu = null; renderSideMenus(); ({ know: renderKnow, ship: renderShip, conv: renderConvs })[b.dataset.sec](); markCurrent(); return; }
  if (act === 'palette') { openPalette(); return; }
  if (act === 'linked-know') { openSpecial('@repos'); return; }
  if (act === 'neurones') { openSpecial('@neurones'); return; }""")
rep("S.side = true; layout(); focusAfter('#search', $('.sidebar'));", "openPalette();", 2)
rep("  if (k === 'b') { e.preventDefault(); S.side = !S.side; store.set('side', S.side); layout(); }",
    "  if (k === 'b') { e.preventDefault(); S.side = !S.side; store.set('side', S.side); layout(); }\n  if (k === 'n') { e.preventDefault(); goHome(); }")
splice("$('#search').addEventListener('keydown', (e) => {", "\n/* ---------- Drag to resize ---------- */", """/* 8.9.3 · la recherche au premier plan : artefacts par clé ou titre, conversations par titre ; vide, elle propose les récents et les documents vivants */
const pal = $('#palette'), palQ = $('#pal-q'), palList = $('#pal-list'); let palSel = 0;
function openPalette() { S.menu = null; renderSideMenus(); palQ.value = ''; palSel = 0; renderPalette(); if (!pal.open) pal.showModal(); palQ.focus(); }
function goHome() { if (pal.open) pal.close(); S.art = false; S.chat = false; S.mobile = 'home'; S.drawer = false; S.menu = null; renderChips(); layout(); focusAfter('#home-input', home); }
function palRows(q) {
  q = q.trim().toLowerCase(); const out = [];
  if (!q) { CONVERSATIONS.slice(0, 3).forEach((c) => out.push({ conv: c })); ['prd', 'architecture', 'design', 'experience', 'product-glossary'].forEach((k) => ARTS[k] && out.push({ k })); return out; }
  CONVERSATIONS.filter((c) => c.t.toLowerCase().includes(q)).slice(0, 3).forEach((c) => out.push({ conv: c }));
  Object.keys(ARTS).filter((k) => k.includes(q) || ARTS[k].title.toLowerCase().includes(q)).slice(0, 8).forEach((k) => out.push({ k }));
  return out;
}
function renderPalette() {
  const q = palQ.value, rows = palRows(q); palSel = Math.min(palSel, Math.max(0, rows.length - 1));
  const row = (r, i) => r.conv
    ? `<li><button class="pal-row" role="option" aria-selected="${i === palSel}" data-conv="${r.conv.id}"><span class="st ${C_STATE[stOf(r.conv)][1]}" aria-hidden="true"></span><span class="rt">${esc(r.conv.t)}</span><span class="when">${fmtWhen(r.conv.when)}</span></button></li>`
    : `<li><button class="pal-row" role="option" aria-selected="${i === palSel}" data-open="${r.k}">${dot(ARTS[r.k].status)}<span class="rt">${esc(ARTS[r.k].title)}</span><span class="rk">${r.k}</span></button></li>`;
  palList.innerHTML = (q.trim() ? '' : '<li class="label mlabel">Récents et documents vivants</li>') + (rows.length ? rows.map(row).join('') : `<li class="pal-empty">Aucun artefact ni conversation pour « ${esc(q)} »</li>`);
  const sel = palList.querySelector('[aria-selected="true"]'); if (sel) sel.scrollIntoView({ block: 'nearest' });
}
palQ.addEventListener('input', () => { palSel = 0; renderPalette(); });
palQ.addEventListener('keydown', (e) => {
  const n = palList.querySelectorAll('.pal-row').length;
  if (e.key === 'ArrowDown') { e.preventDefault(); palSel = Math.min(n - 1, palSel + 1); renderPalette(); }
  else if (e.key === 'ArrowUp') { e.preventDefault(); palSel = Math.max(0, palSel - 1); renderPalette(); }
  else if (e.key === 'Enter') { e.preventDefault(); const sel = palList.querySelector('[aria-selected="true"]'); if (sel) sel.click(); else hint('Aucun artefact ne correspond à « ' + palQ.value + ' »'); }
});
pal.addEventListener('click', (e) => { if (e.target.closest('.pal-row') || e.target === pal) pal.close(); });
""")

# ------------------------------------------------------------------ JS : arbre filtré (pas de chevron : la graisse des lignes qui se déplient suffit)
rep("""function branch(it, type, kidType, kids, meta) {
  reg(it, type, kids);
  return `<details class="grp"><summary data-open=""", """function branch(it, type, kidType, kids, meta, open, allKids) {
  reg(it, type, allKids || kids);
  return `<details class="grp"${open || ''}><summary data-open=""")
rep("const group = (name, items, html) => `<details class=\"grp\"><summary>", "const group = (name, items, html, open) => `<details class=\"grp\"${open || ''}><summary>")
splice('function renderConvs() {', '\nfunction markCurrent() {', """/* 8.9.3 · filtres par section : ce qui n'est pas « tout » se voit dans l'en-tête (compte « n sur N », icône active) */
const FILTERS = {
  know: [['all', 'Tout'], ['todo', 'Brouillons et propositions'], ['ready', 'Prêts et validés'], ['active', 'En cours'], ['done', 'Terminés'], ['blocked', 'Bloqués'], ['retired', 'Retirés']],
  ship: [['live', 'En cours et prêtes'], ['blocked', 'Bloquées'], ['done', 'Terminées'], ['draft', 'Brouillons'], ['all', 'Toutes']],
  conv: [['recent', 'Récentes'], ['a-relire', 'À relire'], ['a-publier', 'À publier'], ['en-cours', 'En cours'], ['all', 'Toutes']],
};
const F_BASE = { know: 'all', ship: 'live', conv: 'recent' }, F_OFF = { know: ['all'], ship: ['all'], conv: ['recent', 'all'] };
S.filters = Object.assign({}, F_BASE, store.get('filters', {}));
const fval = (sec) => (FILTERS[sec].some(([v]) => v === S.filters[sec]) ? S.filters[sec] : F_BASE[sec]);
function fhead(sec, shown, total) {
  const v = fval(sec), on = !F_OFF[sec].includes(v);
  const b = document.querySelector(`.sec-filter[data-sec="${sec}"]`); if (b) b.classList.toggle('on', on);
  const c = $('#cnt-' + sec); if (c) c.textContent = on ? `${shown} sur ${total}` : total;
}
const MONTHS = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'];
const fmtWhen = (w) => String(w).replace(/^(\\d{2})\\/(\\d{2})$/, (m, d, mo) => `${+d} ${MONTHS[+mo - 1]}`);
function renderConvs() {
  const v = fval('conv');
  const list = v === 'recent' ? CONVERSATIONS.slice(0, 3) : v === 'all' ? CONVERSATIONS : CONVERSATIONS.filter((c) => stOf(c) === v);
  const row = (c) => `<button class="row${S.chat && S.conv && S.conv.id === c.id ? ' current' : ''}" data-conv="${c.id}"><span class="rt">${esc(c.t)}</span>${stOf(c) === 'a-relire' ? '<span class="cflag">à relire</span>' : stOf(c) === 'a-publier' ? '<span class="cflag pub">à publier</span>' : ''}<span class="when">${fmtWhen(c.when)}</span></button>`;
  $('#convs').innerHTML = list.length ? list.map(row).join('') : '<p class="row more">Aucune conversation dans ce filtre.</p>';
  fhead('conv', list.length, CONVERSATIONS.length);
  /* le drapeau de l'en-tête : visible quand ce qui attend n'est pas sous les yeux (section repliée ou lignes hors filtre) */
  const sec = $('#sec-conv'), shown = new Set(list.map((c) => c.id));
  const rel = CONVERSATIONS.filter((c) => stOf(c) === 'a-relire'), pub = CONVERSATIONS.filter((c) => stOf(c) === 'a-publier');
  const hidden = (a) => !sec.open || a.some((c) => !shown.has(c.id));
  $('#conv-flag').innerHTML = rel.length && hidden(rel) ? `<span class="cflag">${rel.length} à relire</span>` : pub.length && hidden(pub) ? `<span class="cflag pub">${pub.length} à publier</span>` : '';
}
function renderKnow() {
  const V = window.VAULT, v = fval('know'), keep = (st) => v === 'all' || (FAMILY[st] || 'todo') === v, op = v !== 'all' ? ' open' : '';
  V.capabilities.forEach((c) => { reg(c, 'capability', c.c); c.c.forEach((x) => reg(x, 'requirement')); });
  Object.entries(V.groups).forEach(([name, items]) => items.forEach((i) => reg(i, name)));
  let shown = 0;
  /* documents vivants : les noms standard des fichiers source (design#cp31), pas des titres réécrits */
  const living = [['PRD', 'prd'], ['ARCHITECTURE', 'architecture'], ['DESIGN', 'design'], ['EXPERIENCE', 'experience'], ['PRODUCT-GLOSSARY', 'product-glossary']]
    .map(([t, k]) => ({ k, t, s: (ARTS[k] && ARTS[k].status) || 'draft', p: '' })).filter((d) => keep(d.s));
  shown += living.length;
  const caps = V.capabilities.map((c) => { const kids = c.c.filter((x) => keep(x.s)); if (!keep(c.s) && !kids.length) return ''; shown += 1 + kids.length; return branch(c, 'capability', 'requirement', kids, kids.length, op, c.c); }).filter(Boolean);
  const groups = Object.entries(V.groups).map(([name, items]) => { const kept = items.filter((i) => keep(i.s)); if (!kept.length) return ''; shown += kept.length; return group(name, kept.length, kept.map((i) => leaf(i, name)).join(''), op); }).filter(Boolean);
  $('#know').innerHTML = (living.map((d) => leaf(d, d.k, '')).join('') + (caps.length ? group('Capabilities', caps.length, caps.join(''), op) : '') + groups.join('')) || '<p class="row more">Rien dans ce filtre.</p>';
  const total = 5 + V.capabilities.length + V.capabilities.reduce((a, c) => a + c.c.length, 0) + Object.values(V.groups).reduce((a, g) => a + g.length, 0);
  fhead('know', shown, total);
}
function renderShip() {
  const V = window.VAULT, v = fval('ship');
  V.features.forEach((f) => { reg(f, 'feature', f.c); f.c.forEach((x) => reg(x, 'story')); });
  const SETS = { live: ['in-progress', 'ready', 'blocked'], blocked: ['blocked'], done: ['validated', 'done'], draft: ['draft'] };
  const feats = v === 'all' ? V.features : V.features.filter((f) => SETS[v].includes(f.s));
  $('#ship').innerHTML = feats.map((f) => {
    const done = f.c.filter((c) => c.s === 'done').length;
    return f.c.length ? branch(f, 'feature', 'story', f.c, `${done}/${f.c.length}`) : leaf(f, 'feature', '');
  }).join('') || '<p class="row more">Rien dans ce filtre.</p>';
  fhead('ship', feats.length, V.features.length);
}""")

# ------------------------------------------------------------------ JS : page Méthode à onglets, init
rep("function renderSpecial(k) { $('#doc').innerHTML = k === '@agents' ? agentsHtml() : k === '@types' ? typesHtml() : k === '@custom' ? customHtml() : k === '@repos' ? reposHtml() : k === '@convs' ? convsHtml() : reviewHtml(convById(k.split(':')[1]) || S.conv); renderHighlight(); }",
    """const linkedTabs = (k) => `<nav class="seg mtabs" aria-label="Connaissances reliées"><button type="button" aria-checked="${k === '@repos'}" data-act="linked-know">Repositories</button><button type="button" aria-checked="${k === '@neurones'}" data-act="neurones">Neurones</button></nav>`;
const neuronesHtml = () => `<article class="doc"><div class="doc-inner"><h1>Neurones</h1><p class="meta"><span>Aucun espace Neurones relié</span></p>
  <div class="err-plain"><h2>Aucun espace Neurones n’est relié à agf-studio.</h2><p>Relier un espace Neurones apportera ses connaissances aux agents, à côté du vault et des repositories. Ce qui sera relié, et comment, reste à définir.</p></div></div></article>`;
const methodTabs = (k) => `<nav class="seg mtabs" aria-label="Méthode"><button type="button" aria-checked="${k === '@types'}" data-act="method" data-k="types">Artefacts et cycles de vie</button><button type="button" aria-checked="${k === '@custom'}" data-act="method" data-k="custom">Personnalisation</button></nav>`;
function renderSpecial(k) { $('#doc').innerHTML = k === '@agents' ? agentsHtml() : k === '@types' ? typesHtml() : k === '@custom' ? customHtml() : k === '@repos' ? reposHtml() : k === '@neurones' ? neuronesHtml() : k === '@convs' ? convsHtml() : reviewHtml(convById(k.split(':')[1]) || S.conv); const tabs = k === '@types' || k === '@custom' ? methodTabs(k) : k === '@repos' || k === '@neurones' ? linkedTabs(k) : ''; if (tabs) { const h = $('#doc .doc-inner'); if (h) h.insertAdjacentHTML('afterbegin', tabs); } renderHighlight(); }""")
rep("$('#cnt-agents').textContent = M.agents.length || ''; $('#cnt-types').textContent = M.types.length || ''; renderRepoCount();",
    "renderRepoCount();")
rep("renderConvs(); renderKnow(); renderShip();\n", "renderConvs(); renderKnow(); renderShip(); $('#sec-conv').addEventListener('toggle', renderConvs);\n")

# ------------------------------------------------------------------ 8.8 retouche (même soir) : plus de disque teinté derrière les illustrations d'agents, illisible en petit ; les teintes restent sur la puce de mention
rep(".who-line .ag-img.xs { width: 28px; height: 28px; padding: 3px; border-radius: 50%; background: var(--tint, var(--surface)); }",
    ".who-line .ag-img.xs { width: 28px; height: 28px; }")
rep(".agent-card > .ag-img { width: 72px; height: 72px; padding: 8px; border-radius: 50%; background: var(--tint, var(--surface)); object-fit: contain; }",
    ".agent-card > .ag-img { width: 72px; height: 72px; object-fit: contain; }")
rep(".mention-pop .ag-img.xs { width: 24px; height: 24px; padding: 2px; border-radius: 50%; background: var(--tint, var(--surface)); }",
    ".mention-pop .ag-img.xs { width: 24px; height: 24px; }")

rep("k === '@types' ? 'Cycles de vie' : k === '@custom' ? 'Personnalisation' : k === '@repos' ? 'Repositories liés' : k === '@convs' ? 'Conversations'", "k === '@types' || k === '@custom' ? 'Méthode' : k === '@repos' || k === '@neurones' ? 'Connaissances reliées' : k === '@convs' ? 'Conversations'")

# ------------------------------------------------------------------ pages de l'outil sans onglet
rep("""function openSpecial(key) {
  if (!S.tabs.includes(key)) S.tabs.push(key);""", """const isTool = (k) => !!k && k.startsWith('@') && !k.startsWith('@review:');
function openSpecial(key) {
  if (!S.tabs.includes(key) && !isTool(key)) S.tabs.push(key);""")
rep("if (act === 'art') { if (S.tabs.length) { S.art = !S.art; }", "if (act === 'art') { if (S.tabs.length || isTool(S.active)) { S.art = !S.art; }")
rep("if (k === '\\\\') { e.preventDefault(); if (S.tabs.length) {", "if (k === '\\\\') { e.preventDefault(); if (S.tabs.length || isTool(S.active)) {")
rep("  if (!S.tabs.length) { S.art = false; S.mobile = S.chat ? 'chat' : 'home'; }", "  if (!S.tabs.length && !isTool(S.active)) { S.art = false; S.mobile = S.chat ? 'chat' : 'home'; }")
rep("k === '@agents' ? 'Équipe des agents'", "k === '@agents' ? 'Vos agents'")
rep('<div class="doc-inner"><h1>Équipe des agents</h1>', '<div class="doc-inner"><h1>Vos agents</h1>')
# l'onglet entier est cliquable (titre, clé, marges), pas seulement son titre ; la croix garde son rôle
rep("t.querySelector('.t').onclick = () => { if (S.active === k) return;", "t.style.cursor = 'pointer'; t.onclick = (e) => { if (e.target.closest('.x') || S.active === k) return;")
# 8.10 · le Developer ne dort plus : humeur celebrate au lieu d'idle (décision PO)
rep("'agf-architect': 'rest', 'agf-dev': 'idle' }", "'agf-architect': 'rest', 'agf-dev': 'celebrate' }")

# ------------------------------------------------------------------ 8.10 · les mentions d'agents en kebab-case minuscule (@product-manager), décision PO
rep("const agentByTitle = (t) => M.agents.find((a) => a.title.toLowerCase() === t.toLowerCase());",
    "const agentByTitle = (t) => M.agents.find((a) => a.title.toLowerCase() === t.toLowerCase());\nconst handle = (a) => a.title.toLowerCase().replace(/\\s+/g, '-');\nconst agentByHandle = (h) => M.agents.find((a) => handle(a) === String(h).toLowerCase());")
rep("const MENTION_RE = /@(Supervisor|Product Manager|Business Analyst|UX Designer|Architect|Developer)\\b/;",
    "const MENTION_RE = /@(supervisor|product-manager|business-analyst|ux-designer|architect|developer)\\b/;")
rep("const script = scriptFor(text), mm = text.match(MENTION_RE); if (mm) script.voice = mm[1];",
    "const script = scriptFor(text), mm = text.match(MENTION_RE); if (mm) { const ag = agentByHandle(mm[1]); script.voice = ag ? ag.title : mm[1]; }")
rep("(x, t) => { const a = agentByTitle(t); return `<span class=\"mention\"", "(x, t) => { const a = agentByHandle(t); return `<span class=\"mention\"")
rep("m = before.match(/(?:^|\\s)@([\\p{L} ]{0,20})$/u);", "m = before.match(/(?:^|\\s)@([\\p{L}\\- ]{0,20})$/u);")
rep("list = agentsSorted().filter((a) => !q || a.title.toLowerCase().includes(q) || a.persona.toLowerCase().includes(q));",
    "list = agentsSorted().filter((a) => !q || handle(a).includes(q.replace(/\\s+/g, '-')) || a.title.toLowerCase().includes(q) || a.persona.toLowerCase().includes(q));")
rep("data-mention=\"${esc(a.title)}\">${agentImg(a, 'xs')}<span class=\"mp-n\">${esc(a.title)}</span><span class=\"mp-p\">${esc(a.persona)}</span>",
    "data-mention=\"${handle(a)}\">${agentImg(a, 'xs')}<span class=\"mp-n\">@${handle(a)}</span><span class=\"mp-p\">${esc(a.persona)} · ${esc(a.title)}</span>")
rep("<h2>${esc(a.persona)} · ${esc(a.title)}</h2><code>@${esc(a.title)}</code>", "<h2>${esc(a.persona)} · ${esc(a.title)}</h2><code>@${handle(a)}</code>")
# passe finale : le menu de l'espace ne porte plus les repositories
rep('title="Espace : changer, repositories"', 'title="Espace : changer"')
# passe finale : les dates des conversations en mots ou en mois partout (menu de l'en-tête de conversation, page Conversations), pas seulement dans le menu latéral
rep('class="when">${x.when}</span>', 'class="when">${fmtWhen(x.when)}</span>')
rep('class="when">${c.when}</span>', 'class="when">${fmtWhen(c.when)}</span>')

open(p, 'w', encoding='utf-8').write(s)
print('patched', p, len(s))
