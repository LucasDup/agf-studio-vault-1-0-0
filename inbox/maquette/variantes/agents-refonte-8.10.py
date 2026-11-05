#!/usr/bin/env python3
"""Génère les trois directions de refonte des illustrations d'agents (revue § 8.10).

Sortie : maquette/agents/variantes/<direction>/<agent>.svg, humeur « rest » pour les six agents,
plus un relevé de contraste (JSON) imprimé sur stdout. Ne touche ni index.html ni agents/*.svg.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'agents', 'variantes')

TOK = {
    'background': '#ffffff', 'surface': '#f5f3ed', 'ink': '#4b3c3c', 'ink-muted': '#6e6a5f',
    'bezel': '#f5f3ed', 'bezel-shade': '#ece8df', 'sheen': '#675a5a', 'photon': '#69cd59',
    'arch-agent': '#379827', 'sun': '#ffcd00', 'navy': '#1d418a', 'pink': '#c83764',
    'cyan': '#00a3e0', 'orange': '#ea7700', 'green': '#10833b', 'photon-strong': '#317c25',
}
INK, WHITE, PHOTON = TOK['ink'], '#ffffff', TOK['photon']

# (id, prénom, rôle, jeton de couleur de rôle — table § 4.2, Supervisor en arch-agent pour garder l'œil seul photon pur)
AGENTS = [
    ('agf-super-agent', 'Alex', 'Supervisor', 'arch-agent'),
    ('agf-pm', 'John', 'Product Manager', 'sun'),
    ('agf-analyst', 'Mary', 'Business Analyst', 'navy'),
    ('agf-ux-designer', 'Sally', 'UX Designer', 'pink'),
    ('agf-architect', 'Winston', 'Architect', 'cyan'),
    ('agf-dev', 'Amelia', 'Developer', 'orange'),
]

def hex2rgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def rgb2hex(c): return '#%02x%02x%02x' % tuple(max(0, min(255, round(v))) for v in c)
def mix(a, b, t):
    a, b = hex2rgb(a), hex2rgb(b); return rgb2hex(tuple(a[i] + (b[i] - a[i]) * t for i in range(3)))
def lum(h):
    def ch(v):
        v /= 255; return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = hex2rgb(h); return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)
def contrast(a, b):
    la, lb = lum(a), lum(b); return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)

def mark_colour(base):
    """Couleur du pictogramme de rôle : ink si ≥ 3:1 sur le corps, sinon blanc."""
    return INK if contrast(INK, base) >= 3 else WHITE

def svg(label, viewbox, body):
    return (f'<svg role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="{viewbox}">{body}</svg>\n')

# ---------------------------------------------------------------- direction 1 : capsule saturée
# Géométrie de agents/rest.svg à l'identique ; seuls changent la couleur du corps et des mains,
# le cadrage (carré) et la hauteur de vol (ombre rapprochée).
CAP = 'M-52,-39 L-52,0 A52,44.2 0 0 0 52,0 L52,-39 A52,49.4 0 0 0 -52,-39 Z'
def capsule_saturee(aid, base):
    shade = mix(base, INK, 0.22)
    u = aid.replace('-', '')
    def hand(cx, cy, k):
        return (f'<clipPath id="{u}h{k}"><circle cx="{cx}" cy="{cy}" r="12.5"/></clipPath>'
                f'<g clip-path="url(#{u}h{k})"><circle cx="{cx}" cy="{cy}" r="12.5" fill="{shade}"/>'
                f'<circle cx="{cx - 3.1}" cy="{cy - 3.1}" r="11.9" fill="{base}"/></g>'
                f'<circle cx="{cx}" cy="{cy}" r="12.5" fill="none" stroke="{INK}" stroke-width="2.42"/>')
    b = (f'<ellipse cx="0" cy="62" rx="40" ry="13" fill="{INK}" fill-opacity="0.14"/>'
         f'<clipPath id="{u}c"><path d="{CAP}"/></clipPath>'
         f'<path d="{CAP}" fill="{base}"/>'
         f'<g clip-path="url(#{u}c)"><path d="{CAP}" fill="{shade}"/>'
         f'<ellipse cx="-10.4" cy="-29.9" rx="51" ry="66.3" fill="{base}"/></g>'
         f'<path d="M-52,-39 A52,29.9 0 0 0 52,-39" fill="none" stroke="{INK}" stroke-width="1.45" opacity="0.5"/>'
         f'<path d="{CAP}" fill="none" stroke="{INK}" stroke-width="2.42" stroke-linejoin="round"/>'
         f'<circle cx="0" cy="-48.1" r="33.8" fill="{TOK["bezel"]}"/>'
         f'<path d="M-21.6,-22.1 A33.8,33.8 0 0 0 33.8,-48.1 A25.5,25.5 0 0 1 -16.3,-28.5 Z" fill="{TOK["bezel-shade"]}"/>'
         f'<circle cx="0" cy="-48.1" r="33.8" fill="none" stroke="{INK}" stroke-width="1.93"/>'
         f'<circle cx="0" cy="-48.1" r="25.5" fill="{INK}" stroke="{INK}" stroke-width="1.93"/>'
         f'<clipPath id="{u}p"><circle cx="0" cy="-48.1" r="25.5"/></clipPath>'
         f'<g clip-path="url(#{u}p)"><circle cx="3.1" cy="-43.5" r="25.5" fill="{TOK["sheen"]}"/>'
         f'<circle cx="1.3" cy="-47.6" r="24.7" fill="{INK}"/><circle cx="0" cy="-48.1" r="12.5" fill="{PHOTON}"/></g>'
         f'<path d="M-18.9,-53 Q-17.8,-58.8 -12.7,-60.3" fill="none" stroke="{WHITE}" stroke-width="2.73" stroke-linecap="round" opacity="0.9"/>'
         f'<circle cx="-19.2" cy="-47.5" r="1.5" fill="{WHITE}" opacity="0.9"/>'
         + hand(-70.2, 20.8, 'l') + hand(70.2, 20.8, 'r'))
    return svg(f'Agentic Factory agent, rest, {aid}, capsule saturée', '-86 -92 172 172', b)

# ---------------------------------------------------------------- direction 2 : silhouette
# Cadre carré 64, capsule plus trapue qui remplit le cadre, œil agrandi, mains rentrées,
# pas d'ombre de vol, pictogramme de rôle sur le corps (ink ou blanc selon le contraste).
SIL = 'M9,28 L9,36 A23,20 0 0 0 55,36 L55,28 A23,22 0 0 0 9,28 Z'
def marks(role, mc):
    sw = f'stroke="{mc}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    return {
        'Supervisor': f'<path d="M32,44 L33.6,47.4 37,49 33.6,50.6 32,54 30.4,50.6 27,49 30.4,47.4 Z" fill="{mc}"/>',
        'Product Manager': (f'<path d="M25,46.5 l1.8,1.8 3.2,-3.4 M33,46 h6.5 M25,52 l1.8,1.8 3.2,-3.4 M33,51.5 h6.5" {sw}/>'),
        'Business Analyst': (f'<rect x="25.5" y="49.5" width="3.5" height="4" rx="0.6" fill="{mc}"/>'
                             f'<rect x="30.5" y="47" width="3.5" height="6.5" rx="0.6" fill="{mc}"/>'
                             f'<rect x="35.5" y="44.5" width="3.5" height="9" rx="0.6" fill="{mc}"/>'),
        'UX Designer': f'<path d="M34.4,44 L36.6,46.2 L29.6,53.2 L26.8,53.8 L27.4,51 Z" fill="{mc}"/>',
        'Architect': (f'<rect x="24.5" y="44.5" width="7" height="4" rx="0.5" fill="{mc}"/>'
                      f'<rect x="32.5" y="44.5" width="7" height="4" rx="0.5" fill="{mc}"/>'
                      f'<rect x="28.5" y="49.5" width="7" height="4" rx="0.5" fill="{mc}"/>'),
        'Developer': f'<path d="M27.5,45 l-4,4 4,4 M36.5,45 l4,4 -4,4 M33.5,44.5 l-3,9" {sw}/>',
    }[role]

def silhouette(aid, role, base):
    shade = mix(base, INK, 0.22); mc = mark_colour(base)
    u = aid.replace('-', '')
    def hand(cx, cy, k):
        return (f'<clipPath id="{u}h{k}"><circle cx="{cx}" cy="{cy}" r="6.5"/></clipPath>'
                f'<g clip-path="url(#{u}h{k})"><circle cx="{cx}" cy="{cy}" r="6.5" fill="{shade}"/>'
                f'<circle cx="{cx - 1.6}" cy="{cy - 1.6}" r="6.2" fill="{base}"/></g>'
                f'<circle cx="{cx}" cy="{cy}" r="6.5" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    b = (f'<clipPath id="{u}c"><path d="{SIL}"/></clipPath>'
         f'<path d="{SIL}" fill="{base}"/>'
         f'<g clip-path="url(#{u}c)"><path d="{SIL}" fill="{shade}"/>'
         f'<ellipse cx="27" cy="24" rx="22" ry="30" fill="{base}"/></g>'
         f'<path d="M9,28 A23,13 0 0 0 55,28" fill="none" stroke="{INK}" stroke-width="1" opacity="0.5"/>'
         f'<path d="{SIL}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
         f'<circle cx="32" cy="27" r="15" fill="{TOK["bezel"]}"/>'
         f'<path d="M22.36,38.49 A15,15 0 0 0 47,27 A11.5,11.5 0 0 1 24.61,35.81 Z" fill="{TOK["bezel-shade"]}"/>'
         f'<circle cx="32" cy="27" r="15" fill="none" stroke="{INK}" stroke-width="1.3"/>'
         f'<circle cx="32" cy="27" r="11.5" fill="{INK}"/>'
         f'<clipPath id="{u}p"><circle cx="32" cy="27" r="11.5"/></clipPath>'
         f'<g clip-path="url(#{u}p)"><circle cx="33.4" cy="29.1" r="11.5" fill="{TOK["sheen"]}"/>'
         f'<circle cx="32.6" cy="27.2" r="11.1" fill="{INK}"/><circle cx="32" cy="27" r="6.2" fill="{PHOTON}"/></g>'
         f'<path d="M23.5,24.8 Q24,22.2 26.3,21.5" fill="none" stroke="{WHITE}" stroke-width="1.25" stroke-linecap="round" opacity="0.9"/>'
         f'<circle cx="23.3" cy="27.3" r="0.7" fill="{WHITE}" opacity="0.9"/>'
         + marks(role, mc) + hand(9, 47, 'l') + hand(55, 47, 'r'))
    return svg(f'Agentic Factory agent, rest, {aid}, silhouette', '0 0 64 64', b)

# ---------------------------------------------------------------- direction 3 : œil-hublot
# L'agent réduit à son œil : disque de la couleur de rôle, lunette surface, pupille ink, photon.
def oeil_hublot(aid, base):
    shade = mix(base, INK, 0.22)
    u = aid.replace('-', '')
    b = (f'<clipPath id="{u}d"><circle cx="32" cy="32" r="29.5"/></clipPath>'
         f'<circle cx="32" cy="32" r="29.5" fill="{shade}"/>'
         f'<g clip-path="url(#{u}d)"><circle cx="29.5" cy="29.5" r="29" fill="{base}"/></g>'
         f'<circle cx="32" cy="32" r="29.5" fill="none" stroke="{INK}" stroke-width="2"/>'
         f'<circle cx="32" cy="32" r="21.5" fill="{TOK["bezel"]}"/>'
         f'<path d="M18.18,48.47 A21.5,21.5 0 0 0 53.5,32 A16.5,16.5 0 0 1 21.39,44.64 Z" fill="{TOK["bezel-shade"]}"/>'
         f'<circle cx="32" cy="32" r="21.5" fill="none" stroke="{INK}" stroke-width="1.3"/>'
         f'<circle cx="32" cy="32" r="16.5" fill="{INK}"/>'
         f'<clipPath id="{u}p"><circle cx="32" cy="32" r="16.5"/></clipPath>'
         f'<g clip-path="url(#{u}p)"><circle cx="34" cy="35" r="16.5" fill="{TOK["sheen"]}"/>'
         f'<circle cx="32.8" cy="32.3" r="16" fill="{INK}"/><circle cx="32" cy="32" r="9" fill="{PHOTON}"/></g>'
         f'<path d="M19.8,28.8 Q20.5,25.1 23.8,24.1" fill="none" stroke="{WHITE}" stroke-width="1.77" stroke-linecap="round" opacity="0.9"/>'
         f'<circle cx="19.6" cy="32.4" r="1" fill="{WHITE}" opacity="0.9"/>')
    return svg(f'Agentic Factory agent, rest, {aid}, œil-hublot', '0 0 64 64', b)

def main():
    report = []
    for aid, name, role, tok in AGENTS:
        base = TOK[tok]
        for d, s in (('capsule-saturee', capsule_saturee(aid, base)),
                     ('silhouette', silhouette(aid, role, base)),
                     ('oeil-hublot', oeil_hublot(aid, base))):
            os.makedirs(os.path.join(OUT, d), exist_ok=True)
            with open(os.path.join(OUT, d, aid + '.svg'), 'w', encoding='utf-8') as f:
                f.write(s)
        report.append({
            'id': aid, 'name': name, 'role': role, 'token': tok, 'hex': base,
            'on_background': round(contrast(base, TOK['background']), 2),
            'on_surface': round(contrast(base, TOK['surface']), 2),
            'ink_on_body': round(contrast(INK, base), 2),
            'white_on_body': round(contrast(WHITE, base), 2),
            'photon_on_body': round(contrast(PHOTON, base), 2),
            'mark': 'ink' if mark_colour(base) == INK else 'white',
        })
    json.dump(report, sys.stdout, indent=1, ensure_ascii=False)

if __name__ == '__main__':
    main()
