#!/usr/bin/env python3
import math
from astropy.coordinates import get_body_barycentric
from astropy.time import Time

W, H = 600, 300
cx, cy = W // 2, H // 2
max_r = min(cx, cy) - 30

COLORS = {
    'bg': '#0a0508', 'sun': '#ffcc00', 'mercury': '#dcdcdc',
    'venus': '#ffdc96', 'earth': '#50b4ff', 'mars': '#ff5050',
    'jupiter': '#ffb464', 'saturn': '#f0e6b4', 'uranus': '#64ffc8',
    'neptune': '#6496ff', 'orbit': '#9b59b6', 'zodiac': '#9b59b6',
    'text': '#c2c0c2', 'title': '#ffcc00',
}

PLANETS = [
    ('Mercurio', 0.387, 3, 'mercury'), ('Venus', 0.723, 4, 'venus'),
    ('Terra', 1.000, 4, 'earth'), ('Marte', 1.524, 4, 'mars'),
    ('Jupiter', 5.203, 6, 'jupiter'), ('Saturno', 9.537, 5, 'saturn'),
    ('Urano', 19.19, 4, 'uranus'), ('Netuno', 30.07, 4, 'neptune'),
]

t = Time.now()
positions = {}

for name, r_au, size, key in PLANETS:
    try:
        bp = get_body_barycentric(key, t)
        bx, by = bp.x.to_value('au'), bp.y.to_value('au')
        lon = math.degrees(math.atan2(by, bx))
        r = min(r_au * 12, max_r - 20)
        px = cx + r * math.cos(math.radians(lon))
        py = cy + r * math.sin(math.radians(lon))
        positions[key] = {'x': px, 'y': py, 'lon': lon, 'color': COLORS[key], 'size': size, 'name': name}
    except:
        pass

sun_lon = (positions['earth']['lon'] + 180) % 360 if 'earth' in positions else 0
ZODIAC = ['Ari','Tau','Gem','Can','Leo','Vir','Lib','Sco','Sag','Cap','Aqu','Pis']
sun_sign = ZODIAC[int(sun_lon / 30)]
sun_deg = sun_lon % 30

svg = []
svg.append('<svg width="%d" height="%d" xmlns="http://www.w3.org/2000/svg" style="background:%s">' % (W, H, COLORS['bg']))
svg.append('<circle cx="%d" cy="%d" r="%.1f" stroke="%s" fill="none" opacity="0.5"/>' % (cx, cy, max_r-5, COLORS['zodiac']))

for _, r_au, _, key in PLANETS:
    r = min(r_au * 12, max_r - 20)
    svg.append('<circle cx="%d" cy="%d" r="%.1f" stroke="%s" fill="none" opacity="0.4"/>' % (cx, cy, r, COLORS['orbit']))

svg.append('<circle cx="%d" cy="%d" r="6" fill="%s"/>' % (cx, cy, COLORS['sun']))

for key, d in positions.items():
    svg.append('<circle cx="%.1f" cy="%.1f" r="%d" fill="%s"/>' % (d['x'], d['y'], d['size'], d['color']))

lx, ly = W - 130, 25
svg.append('<text x="%d" y="%d" fill="%s" font-size="11" font-weight="bold" font-family="monospace">PLANETAE</text>' % (lx, ly, COLORS['title']))

for i, (name, _, _, key) in enumerate(PLANETS):
    y = ly + 22 + (i * 16)
    color = COLORS[key]
    svg.append('<circle cx="%d" cy="%d" r="3" fill="%s"/>' % (lx+5, y-3, color))
    svg.append('<text x="%d" y="%d" fill="%s" font-size="9" font-family="monospace">%s</text>' % (lx+15, y, COLORS['text'], name))
    if key in positions:
        sign = ZODIAC[int(positions[key]['lon'] / 30)]
        deg = positions[key]['lon'] % 30
        svg.append('<text x="%d" y="%d" fill="%s" font-size="8" font-family="monospace">%s %.0f°</text>' % (lx+75, y, COLORS['orbit'], sign, deg))

sun_y = ly + 22 + (len(PLANETS) * 16) + 5
svg.append('<circle cx="%d" cy="%d" r="4" fill="%s"/>' % (lx+5, sun_y-3, COLORS['sun']))
svg.append('<text x="%d" y="%d" fill="%s" font-size="9" font-weight="bold" font-family="monospace">Sol %s %.0f°</text>' % (lx+15, sun_y, COLORS['sun'], sun_sign, sun_deg))

svg.append('</svg>')

with open('/tmp/goetia_solar.svg', 'w') as f:
    f.write('\n'.join(svg))

print('OK')
