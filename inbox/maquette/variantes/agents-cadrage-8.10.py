#!/usr/bin/env python3
"""8.10 · cadrage : un seul cadre carré pour les six agents, centré sur le pivot de la capsule (même corps, même taille, même place dans la boîte),
ombre de vol juste sous le corps, accessoires ramenés dans le cadre (bulle, tableau, confettis réduits et rapprochés). À lancer après agents-saturation-8.10.py.
Repères : dans chaque fichier, le groupe principal tourne autour du pivot (centre de la capsule) ; relatif au pivot, le corps va de -56 (haut de l'œil) à +70 (bas de la capsule), les mains à ±85."""
import os, re
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'agents')
S, TOP = 208.0, 98.0          # côté du cadre ; hauteur au-dessus du pivot (il reste 110 dessous : corps 70, écart 8, ombre 24, marge 8)
SH_RX, SH_RY, GAP, BODY_BOTTOM = 35.4, 12.0, 8.0, 70.2
# décalage horizontal du cadre et transformation des accessoires (tout ce qui suit la seconde main), par fichier
TUNE = {
    'agf-super-agent.svg': dict(offx=8),                                   # hello : main levée et traits de mouvement à droite
    'agf-pm.svg': dict(offx=0, prop='translate(15,-122) scale(0.8) translate(-60,140)'),   # presenting : tableau rapproché et réduit
    'agf-analyst.svg': dict(offx=0, prop='translate(31,-80) scale(0.5) translate(-31,80)'),  # thinking : bulle réduite autour de son point d'attache
    'agf-ux-designer.svg': dict(offx=0),
    'agf-architect.svg': dict(offx=0),
    'agf-dev.svg': dict(offx=0, prop='translate(0,-100) scale(0.66) translate(0,100)'),  # celebrate : confettis resserrés
}
SH = re.compile(r'<ellipse cx="(-?[\d.]+)" cy="104\.0" rx="[\d.]+" ry="[\d.]+" fill="#4B3C3C" stroke="#4B3C3C" stroke-width="0" fill-opacity="0\.14">')
PIVOT = re.compile(r'<g transform="rotate\((-?[\d.]+) (-?[\d.]+) (-?[\d.]+)\)">')
HAND = re.compile(r'<ellipse cx="-?[\d.]+" cy="-?[\d.]+" rx="12\.5" ry="12\.5" fill="none" stroke="#4B3C3C"[^>]*></ellipse>')
for f, t in TUNE.items():
    p = os.path.join(A, f); s = open(p, encoding='utf-8').read()
    pm = PIVOT.search(s); assert pm, f
    px, py = float(pm.group(2)), float(pm.group(3))
    m = SH.search(s); assert m, f
    cy = round(py + BODY_BOTTOM + GAP + SH_RY, 1)
    s = s.replace(m.group(0), f'<ellipse cx="{px}" cy="{cy}" rx="{SH_RX}" ry="{SH_RY}" fill="#4B3C3C" stroke="#4B3C3C" stroke-width="0" fill-opacity="0.14">')
    if t.get('prop'):
        hands = list(HAND.finditer(s)); assert len(hands) == 2, (f, len(hands))
        i = hands[1].end(); j = s.rfind('</g>'); assert j > i, f
        s = s[:i] + f'<g class="prop" transform="{t["prop"]}">' + s[i:j] + '</g>' + s[j:]
    vx, vy = round(px - S / 2 + t.get('offx', 0), 1), round(py - TOP, 1)
    old = 'viewBox="-125 -172 250 317" width="480" height="610"'; assert s.count(old) == 1, f
    s = s.replace(old, f'viewBox="{vx} {vy} {S:g} {S:g}" width="480" height="480"')
    open(p, 'w', encoding='utf-8').write(s); print(f, 'pivot', px, py, 'ombre', cy, 'cadre', vx, vy)
