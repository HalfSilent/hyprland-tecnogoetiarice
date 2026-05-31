#!/usr/bin/env python3
import math

from astropy.coordinates import get_body_barycentric
from astropy.time import Time

W, H = 600, 310
max_r = 125  # Reduzido para caber melhor
cx, cy = 310, 155  # Centro movido para a direita (era 280)

COLORS = {
    "bg": "#0a0508",
    "sun": "#ffcc00",
    "sun_glow": "#ff6600",
    "mercury": "#e0e0e0",
    "venus": "#ffe4b5",
    "earth": "#4fc3f7",
    "mars": "#ff4444",
    "jupiter": "#ffb347",
    "saturn": "#f4e4c1",
    "uranus": "#40e0d0",
    "neptune": "#4169e1",
    "orbit": "#9b59b6",
    "orbit_dim": "#4a306d",
    "zodiac": "#9b59b6",
    "zodiac_dim": "#6b4190",
    "text": "#c2c0c2",
    "text_dim": "#7a7a7a",
    "title": "#ffcc00",
    "accent": "#00ffff",
}

ZODIAC_SYM = ["♈", "♉", "♊", "♋", "♌", "♍", "♎", "♏", "♐", "♑", "♒", "♓"]
ZODIAC_NAME = [
    "Ari",
    "Tau",
    "Gem",
    "Can",
    "Leo",
    "Vir",
    "Lib",
    "Sco",
    "Sag",
    "Cap",
    "Aqu",
    "Pis",
]

PLANETS = [
    ("Mercurio", 0.387, 3, "mercury"),
    ("Venus", 0.723, 4, "venus"),
    ("Terra", 1.000, 4, "earth"),
    ("Marte", 1.524, 4, "mars"),
    ("Jupiter", 5.203, 6, "jupiter"),
    ("Saturno", 9.537, 5, "saturn"),
    ("Urano", 19.19, 4, "uranus"),
    ("Netuno", 30.07, 4, "neptune"),
]

t = Time.now()
positions = {}

for name, r_au, size, key in PLANETS:
    try:
        bp = get_body_barycentric(key, t)
        bx, by = bp.x.to_value("au"), bp.y.to_value("au")
        lon = math.degrees(math.atan2(by, bx))
        r = min(r_au * 9.5, max_r - 15)
        px = cx + r * math.cos(math.radians(lon))
        py = cy + r * math.sin(math.radians(lon))
        positions[key] = {
            "x": px,
            "y": py,
            "lon": lon,
            "color": COLORS[key],
            "size": size,
            "name": name,
        }
    except:
        pass

sun_lon = (positions["earth"]["lon"] + 180) % 360 if "earth" in positions else 0
sun_sign_idx = int(sun_lon / 30)
sun_sign = ZODIAC_NAME[sun_sign_idx]
sun_sym = ZODIAC_SYM[sun_sign_idx]
sun_deg = sun_lon % 30

svg = []
svg.append(
    '<svg width="%d" height="%d" xmlns="http://www.w3.org/2000/svg" style="background:%s">'
    % (W, H, COLORS["bg"])
)

svg.append("<defs>")
svg.append(
    '  <filter id="glow"><feGaussianBlur stdDeviation="2"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
)
svg.append(
    '  <radialGradient id="sunGrad"><stop offset="0%%" style="stop-color:%s"/><stop offset="100%%" style="stop-color:%s;stop-opacity:0"/></radialGradient>'
    % (COLORS["sun"], COLORS["sun_glow"])
)
svg.append("</defs>")

# Roda zodiacal
zodiac_r = max_r - 3
for i in range(12):
    ang = math.radians(i * 30)
    x1 = cx + (zodiac_r - 8) * math.cos(ang)
    y1 = cy + (zodiac_r - 8) * math.sin(ang)
    x2 = cx + zodiac_r * math.cos(ang)
    y2 = cy + zodiac_r * math.sin(ang)
    svg.append(
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1" opacity="0.5"/>'
        % (x1, y1, x2, y2, COLORS["zodiac_dim"])
    )
    sx = cx + (zodiac_r + 10) * math.cos(ang + math.radians(15))
    sy = cy + (zodiac_r + 10) * math.sin(ang + math.radians(15))
    color = COLORS["accent"] if i == sun_sign_idx else COLORS["zodiac_dim"]
    svg.append(
        '<text x="%.1f" y="%.1f" fill="%s" font-size="10" text-anchor="middle" dominant-baseline="central">%s</text>'
        % (sx, sy, color, ZODIAC_SYM[i])
    )

svg.append(
    '<circle cx="%d" cy="%d" r="%.1f" stroke="%s" stroke-width="1.5" fill="none" opacity="0.6"/>'
    % (cx, cy, zodiac_r, COLORS["zodiac"])
)

for i, (_, r_au, _, key) in enumerate(PLANETS):
    r = min(r_au * 9.5, max_r - 15)
    svg.append(
        '<circle cx="%d" cy="%d" r="%.1f" stroke="%s" stroke-width="0.6" fill="none" opacity="0.4" stroke-dasharray="2,2"/>'
        % (cx, cy, r, COLORS["orbit"])
    )

svg.append(
    '<circle cx="%d" cy="%d" r="10" fill="url(#sunGrad)" opacity="0.6"/>' % (cx, cy)
)
svg.append(
    '<circle cx="%d" cy="%d" r="5" fill="%s" filter="url(#glow)"/>'
    % (cx, cy, COLORS["sun"])
)

for key, d in positions.items():
    svg.append(
        '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" opacity="0.3" filter="url(#glow)"/>'
        % (d["x"], d["y"], d["size"] + 1.5, d["color"])
    )
    svg.append(
        '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>'
        % (d["x"], d["y"], d["size"], d["color"])
    )

# Painel de legenda - Alinhado
lx, ly = 8, 10
panel_w = 120
panel_h = 295

svg.append(
    '<rect x="%d" y="%d" width="%d" height="%d" fill="%s" opacity="0.3" rx="4"/>'
    % (lx - 4, ly - 8, panel_w, panel_h, COLORS["bg"])
)
svg.append(
    '<rect x="%d" y="%d" width="%d" height="%d" stroke="%s" stroke-width="1" fill="none" opacity="0.5" rx="4"/>'
    % (lx - 4, ly - 8, panel_w, panel_h, COLORS["orbit"])
)

# Título
svg.append(
    '<text x="%d" y="%d" fill="%s" font-size="13" font-weight="bold" font-family="monospace">◆ SYSTEMA</text>'
    % (lx, ly, COLORS["title"])
)
svg.append(
    '<text x="%d" y="%d" fill="%s" font-size="11" font-family="monospace">  SOLARE</text>'
    % (lx, ly + 13, COLORS["text_dim"])
)
svg.append(
    '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>'
    % (lx, ly + 18, lx + 110, ly + 18, COLORS["orbit"])
)

# Cabeçalhos alinhados
current_y = ly + 35
svg.append(
    '<text x="%d" y="%d" fill="%s" font-size="9" font-family="monospace">PLANETA</text>'
    % (lx + 5, current_y, COLORS["text_dim"])
)
svg.append(
    '<text x="%d" y="%d" fill="%s" font-size="9" font-family="monospace">SIGNO</text>'
    % (lx + 72, current_y, COLORS["text_dim"])
)
current_y += 15

# Planetas alinhados
for name, _, _, key in PLANETS:
    if key not in positions:
        continue
    d = positions[key]
    sign_idx = int(d["lon"] / 30)
    sign = ZODIAC_NAME[sign_idx]
    deg = d["lon"] % 30

    # Círculo alinhado
    svg.append(
        '<circle cx="%d" cy="%d" r="3.5" fill="%s"/>'
        % (lx + 5, current_y - 2, d["color"])
    )
    # Nome alinhado
    svg.append(
        '<text x="%d" y="%d" fill="%s" font-size="10" font-family="monospace">%s</text>'
        % (lx + 12, current_y, COLORS["text"], name[:3])
    )
    # Signo alinhado à direita
    sign_color = COLORS["accent"] if sign_idx == sun_sign_idx else COLORS["zodiac"]
    svg.append(
        '<text x="%d" y="%d" fill="%s" font-size="9" font-family="monospace">%s %02d°</text>'
        % (lx + 70, current_y, sign_color, sign, deg)
    )
    current_y += 15

# Sol - Alinhado com o resto
current_y += 5
svg.append(
    '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="0.5" opacity="0.5"/>'
    % (lx, current_y - 6, lx + 110, current_y - 6, COLORS["orbit"])
)
# Círculo do Sol alinhado
svg.append(
    '<circle cx="%d" cy="%d" r="4" fill="%s"/>' % (lx + 5, current_y, COLORS["sun"])
)
# Texto Sol alinhado
svg.append(
    '<text x="%d" y="%d" fill="%s" font-size="11" font-weight="bold" font-family="monospace">Sol</text>'
    % (lx + 15, current_y + 3, COLORS["sun"])
)
# Signo alinhado
svg.append(
    '<text x="%d" y="%d" fill="%s" font-size="10" font-family="monospace">%s %s %.0f°</text>'
    % (lx + 50, current_y + 3, COLORS["title"], sun_sym, sun_sign, sun_deg)
)

# Data
current_y += 20
svg.append(
    '<text x="%d" y="%d" fill="%s" font-size="8" font-family="monospace">Atualizado:</text>'
    % (lx, current_y, COLORS["text_dim"])
)
svg.append(
    '<text x="%d" y="%d" fill="%s" font-size="8" font-family="monospace">%s</text>'
    % (lx, current_y + 11, COLORS["accent"], t.iso[:10])
)

svg.append("</svg>")

with open("/tmp/goetia_solar.svg", "w") as f:
    f.write("\n".join(svg))

print("OK - Simulação centralizada, legendas alinhadas!")
