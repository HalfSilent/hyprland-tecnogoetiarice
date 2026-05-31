#!/usr/bin/env python3
import math
from astropy.coordinates import get_body_barycentric
from astropy.time import Time

W, H = 600, 300
cx, cy = W // 2, H // 2
max_r = min(cx, cy) - 35

COLORS = {
    'bg': '#0a0508', 'sun': '#ffcc00', 'sun_glow': '#ff6600',
    'mercury': '#e0e0e0', 'venus': '#ffe4b5', 'earth': '#4fc3f7',
    'mars': '#ff4444', 'jupiter': '#ffb347', 'saturn': '#f4e4c1',
    'uranus': '#40e0d0', 'neptune': '#4169e1',
    'orbit': '#9b59b6', 'orbit_dim': '#4a306d',
    'zodiac': '#9b59b6', 'zodiac_dim': '#6b4190',
    'text': '#c2c0c2', 'text_dim': '#7a7a7a',
    'title': '#ffcc00', 'accent': '#00ffff',
}

ZODIAC_SYM = ['♈','♉','♊','♋','♌','♍','♎','♏','♐','♑','♒','♓']
ZODIAC_NAME = ['Ari','Tau','Gem','Can','Leo','Vir','Lib','Sco','Sag','Cap','Aqu','Pis']

PLANETS = [
    ('Mercurio', 0.387, 3.5, 'mercury', '☿'),
    ('Venus', 0.723, 4.5, 'venus', '♀'),
    ('Terra', 1.000, 4.5, 'earth', '⊕'),
    ('Marte', 1.524, 4, 'mars', '♂'),
    ('Jupiter', 5.203, 7, 'jupiter', '♃'),
    ('Saturno', 9.537, 6, 'saturn', '♄'),
    ('Urano', 19.19, 5, 'uranus', '⛢'),
    ('Netuno', 30.07, 5, 'neptune', '♆'),
]

t = Time.now()
positions = {}

for name, r_au, size, key, sym in PLANETS:
    try:
        bp = get_body_barycentric(key, t)
        bx, by = bp.x.to_value('au'), bp.y.to_value('au')
        lon = math.degrees(math.atan2(by, bx))
        r = min(r_au * 11, max_r - 25)
        px = cx + r * math.cos(math.radians(lon))
        py = cy + r * math.sin(math.radians(lon))
        positions[key] = {'x': px, 'y': py, 'lon': lon, 'r': r,
                         'color': COLORS[key], 'size': size, 'name': name, 'sym': sym}
    except:
        pass

sun_lon = (positions['earth']['lon'] + 180) % 360 if 'earth' in positions else 0
sun_sign_idx = int(sun_lon / 30)
sun_sign = ZODIAC_NAME[sun_sign_idx]
sun_sym = ZODIAC_SYM[sun_sign_idx]
sun_deg = sun_lon % 30

svg = []
svg.append('<svg width="%d" height="%d" xmlns="http://www.w3.org/2000/svg" style="background:%s">' % (W, H, COLORS['bg']))

# Definições de filtros
svg.append('<defs>')
svg.append('  <filter id="glow" x="-50%%" y="-50%%" width="200%%" height="200%%">')
svg.append('    <feGaussianBlur stdDeviation="2" result="blur"/>')
svg.append('    <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>')
svg.append('  </filter>')
svg.append('  <filter id="sunGlow" x="-100%%" y="-100%%" width="300%%" height="300%%">')
svg.append('    <feGaussianBlur stdDeviation="4" result="blur"/>')
svg.append('    <feMerge><feMergeNode in="blur"/><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>')
svg.append('  </filter>')
svg.append('</defs>')

# Roda zodiacal
zodiac_r = max_r - 2
for i in range(12):
    ang = math.radians(i * 30)
    x1 = cx + (zodiac_r - 8) * math.cos(ang)
    y1 = cy + (zodiac_r - 8) * math.sin(ang)
    x2 = cx + zodiac_r * math.cos(ang)
    y2 = cy + zodiac_r * math.sin(ang)
    svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1" opacity="0.6"/>' % (x1, y1, x2, y2, COLORS['zodiac_dim']))
    sx = cx + (zodiac_r + 12) * math.cos(ang + math.radians(15))
    sy = cy + (zodiac_r + 12) * math.sin(ang + math.radians(15))
    color = COLORS['accent'] if i == sun_sign_idx else COLORS['zodiac_dim']
    svg.append('<text x="%.1f" y="%.1f" fill="%s" font-size="11" text-anchor="middle" dominant-baseline="central">%s</text>' % (sx, sy, color, ZODIAC_SYM[i]))

svg.append('<circle cx="%d" cy="%d" r="%.1f" stroke="%s" stroke-width="1.5" fill="none" opacity="0.7"/>' % (cx, cy, zodiac_r, COLORS['zodiac']))

# Órbitas
for i, (_, r_au, _, key, _) in enumerate(PLANETS):
    r = min(r_au * 11, max_r - 25)
    opacity = 0.5 - (i * 0.04)
    svg.append('<circle cx="%d" cy="%d" r="%.1f" stroke="%s" stroke-width="0.8" fill="none" opacity="%.2f" stroke-dasharray="2,2"/>' % (cx, cy, r, COLORS['orbit'], opacity))

# Sol
svg.append('<circle cx="%d" cy="%d" r="12" fill="url(#sunGrad)" opacity="0.6"/>' % (cx, cy))
svg.append('<circle cx="%d" cy="%d" r="6" fill="%s" filter="url(#glow)"/>' % (cx, cy, COLORS['sun']))

# Planetas
for key, d in positions.items():
    svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" opacity="0.4" filter="url(#glow)"/>' % (d['x'], d['y'], d['size'] + 2, d['color']))
    svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (d['x'], d['y'], d['size'], d['color']))

# Conexões
for key, d in positions.items():
    if key in ['mercury', 'venus', 'mars']:
        svg.append('<line x1="%d" y1="%d" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.5" opacity="0.2"/>' % (cx, cy, d['x'], d['y'], d['color']))

# Painel de legenda
lx, ly = 12, 18
panel_w = 115
panel_h = 265

svg.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" opacity="0.3" rx="4"/>' % (lx - 5, ly - 15, panel_w, panel_h, COLORS['bg']))
svg.append('<rect x="%d" y="%d" width="%d" height="%d" stroke="%s" stroke-width="1" fill="none" opacity="0.5" rx="4"/>' % (lx - 5, ly - 15, panel_w, panel_h, COLORS['orbit']))

# Título - AUMENTADO
svg.append('<text x="%d" y="%d" fill="%s" font-size="13" font-weight="bold" font-family="monospace">◆ SYSTEMA</text>' % (lx, ly, COLORS['title']))
svg.append('<text x="%d" y="%d" fill="%s" font-size="10" font-family="monospace">  SOLARE</text>' % (lx, ly + 14, COLORS['text_dim']))

svg.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>' % (lx, ly + 20, lx + 105, ly + 20, COLORS['orbit']))

# Cabeçalhos - AUMENTADO
current_y = ly + 40
svg.append('<text x="%d" y="%d" fill="%s" font-size="9" font-family="monospace">PLANETA</text>' % (lx + 10, current_y, COLORS['text_dim']))
svg.append('<text x="%d" y="%d" fill="%s" font-size="9" font-family="monospace">SIGNO</text>' % (lx + 75, current_y, COLORS['text_dim']))
current_y += 14

# Lista de planetas - AUMENTADO
for name, _, _, key, sym in PLANETS:
    if key not in positions:
        continue
    d = positions[key]
    sign_idx = int(d['lon'] / 30)
    sign = ZODIAC_NAME[sign_idx]
    deg = d['lon'] % 30
    
    svg.append('<circle cx="%d" cy="%d" r="3.5" fill="%s"/>' % (lx + 5, current_y - 3, d['color']))
    svg.append('<text x="%d" y="%d" fill="%s" font-size="11" font-family="monospace">%s</text>' % (lx + 12, current_y, COLORS['text'], name[:3]))
    
    sign_color = COLORS['accent'] if sign_idx == sun_sign_idx else COLORS['zodiac']
    svg.append('<text x="%d" y="%d" fill="%s" font-size="10" font-family="monospace">%s %02d°</text>' % (lx + 70, current_y, sign_color, sign, deg))
    
    current_y += 18

# Sol - AUMENTADO
current_y += 8
svg.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="0.5" opacity="0.5"/>' % (lx, current_y - 5, lx + 105, current_y - 5, COLORS['orbit']))
svg.append('<circle cx="%d" cy="%d" r="4.5" fill="%s"/>' % (lx + 5, current_y, COLORS['sun']))
svg.append('<text x="%d" y="%d" fill="%s" font-size="12" font-weight="bold" font-family="monospace">Sol</text>' % (lx + 12, current_y + 3, COLORS['sun']))
svg.append('<text x="%d" y="%d" fill="%s" font-size="11" font-family="monospace">%s %s %.0f°</text>' % (lx + 50, current_y + 3, COLORS['title'], sun_sym, sun_sign, sun_deg))

# Data - AUMENTADO
current_y += 25
svg.append('<text x="%d" y="%d" fill="%s" font-size="9" font-family="monospace">Atualizado:</text>' % (lx, current_y, COLORS['text_dim']))
svg.append('<text x="%d" y="%d" fill="%s" font-size="9" font-family="monospace">%s</text>' % (lx, current_y + 12, COLORS['accent'], t.iso[:10]))

svg.append('</svg>')

with open('/tmp/goetia_solar.svg', 'w') as f:
    f.write('\n'.join(svg))

print('OK - Fontes aumentadas!')
