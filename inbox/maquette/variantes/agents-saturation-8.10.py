#!/usr/bin/env python3
"""8.10 · décision PO : réutiliser les illustrations actuelles (humeurs comprises) avec la couleur de rôle pleine à la place de la teinte claire.
Corps et mains : couleur de rôle (table § 4.2, Supervisor en arch-agent) ; côté ombré : couleur de rôle mêlée d'ink à 22 %. Rien d'autre ne change.
Originaux gardés dans agents/variantes/originaux/ ; revenir en arrière : cp agents/variantes/originaux/*.svg agents/"""
import os, re, shutil
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'agents')
ORIG = os.path.join(A, 'variantes', 'originaux')
INK = '#4b3c3c'
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def mix(a, b, t): return '#%02x%02x%02x' % tuple(round(x * (1 - t) + y * t) for x, y in zip(rgb(a), rgb(b)))
import colorsys
DESAT = 0.30  # retour PO : « un peu moins saturé » ; saturation HLS réduite de 30 %, luminosité inchangée
def desat(h, k=DESAT):
    r, g, b = (c / 255 for c in rgb(h)); hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    return '#%02x%02x%02x' % tuple(round(c * 255) for c in colorsys.hls_to_rgb(hh, ll, ss * (1 - k)))
# fichier : (teinte claire actuelle, teinte moyenne actuelle, couleur de rôle)
MAP = {
    'agf-super-agent.svg': ('#cfefca', '#ace4a4', '#379827'),
    'agf-pm.svg': ('#ffefad', '#ffe473', '#ffcd00'),
    'agf-analyst.svg': ('#b7c2da', '#8396bf', '#1d418a'),
    'agf-ux-designer.svg': ('#edbfcd', '#e191aa', '#c83764'),
    'agf-architect.svg': ('#ade2f5', '#73ccee', '#00a3e0'),
    'agf-dev.svg': ('#f8d3ad', '#f3b473', '#ea7700'),
}
# Developer : l'humeur idle (l'agent qui dort) est exclue par le product owner ; le Developer prend l'humeur celebrate, tirée du fichier générique celebrate.svg
def dev_from_celebrate(role, shade):
    s = open(os.path.join(A, 'celebrate.svg'), encoding='utf-8').read()
    s = s.replace('aria-label="Agentic Factory agent, celebrate"', 'aria-label="Agentic Factory agent, celebrate, agf-dev"')
    n0 = len(re.findall(r'fill="#FFFFFF"', s))
    s = re.sub(r'(<path d="M-52\.0,-59\.8[^"]*" fill=")#FFFFFF', r'\1' + role, s)
    s = re.sub(r'(<path d="M-52\.0,-59\.8[^"]*" fill=")#ECE8DF', r'\1' + shade, s)
    s = re.sub(r'(rx="51\.0" ry="66\.3" fill=")#FFFFFF', r'\1' + role, s)
    s = re.sub(r'(r="11\.9" fill=")#FFFFFF', r'\1' + role, s)
    s = re.sub(r'(r="12\.5" fill=")#ECE8DF', r'\1' + shade, s)
    assert s.count(role) == 4 and s.count(shade) == 3, (s.count(role), s.count(shade))
    return s

for f, (light, mid, role) in MAP.items():
    role = desat(role)
    src = os.path.join(ORIG, f)
    if f == 'agf-dev.svg':
        if not os.path.exists(src): shutil.copy2(os.path.join(A, f), src)
        shade = mix(role, INK, 0.22)
        open(os.path.join(A, f), 'w', encoding='utf-8').write(dev_from_celebrate(role, shade)); print(f, 'celebrate', role, shade); continue
    if not os.path.exists(src): shutil.copy2(os.path.join(A, f), src)
    s = open(src, encoding='utf-8').read()
    shade = mix(role, INK, 0.22)
    assert s.count(f'fill="{light}"') >= 3 and s.count(f'fill="{mid}"') >= 2, f
    s = s.replace(f'fill="{light}"', f'fill="{role}"').replace(f'fill="{mid}"', f'fill="{shade}"')
    if f == 'agf-pm.svg':  # le bas de la capsule du PM était en gris bezel-shade, pas en teinte moyenne
        old = 'A52.0,44.2 0 0 0 20.8,0.0 L20.8,-39.0 A52.0,49.4 0 0 0 -83.2,-39.0 Z" fill="#ECE8DF"'
        assert s.count(old) == 1; s = s.replace(old, old.replace('#ECE8DF', shade))
    open(os.path.join(A, f), 'w', encoding='utf-8').write(s)
    print(f, role, shade)
