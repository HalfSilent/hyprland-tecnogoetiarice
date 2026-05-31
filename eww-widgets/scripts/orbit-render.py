#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""orbit-render.py — Systema Solare com Roda Zodiacal & Fundo Escuro
Gera PNG do sistema solar com:
  - Fundo escuro radial com fade circular
  - Roda zodiacal proeminente como anel externo
  - Orbitas planetarias com posicoes reais (Julian Day)
  - Cinturao de asteroides, cometas, nebula wisps
  - Legenda lateral com posicoes zodiacais
Saida: /tmp/goetia_solar.png (850x520)
"""
import math, datetime, random, time
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from astropy.coordinates import get_body_barycentric
from astropy.time import Time

# == Dimensoes (Compactado 30% para acomodar Lunarium) ========================
W, H = 360, 160

# == Paleta Goetia — CORES FORTES E VIBRANTES ================================
PAL = {
    'bg':      (13, 6, 12),
    'sun':     (255, 200, 80),      # Âmbar brilhante (mais forte)
    'mercury': (220, 220, 220),     # Prata brilhante
    'venus':   (255, 220, 150),     # Dourado claro brilhante
    'earth':   (80, 180, 255),      # Azul elétrico
    'mars':    (255, 80, 80),       # Vermelho vivo
    'jupiter': (255, 180, 100),     # Laranja âmbar
    'saturn':  (240, 230, 180),     # Ouro claro
    'uranus':  (100, 255, 200),     # Turquesa brilhante
    'neptune': (100, 150, 255),     # Azul royal
    'orbit':   (180, 100, 255),     # Violeta elétrico (mais brilhante)
    'text':    (255, 255, 255),     # Branco puro (contraste máximo)
    'dim':     (158, 125, 158, 80), # Violeta mais visível
    'label':   (255, 160, 80),      # Âmbar brilhante
    'zodiac':  (200, 120, 255),     # Violeta brilhante
    'zodiac_active': (0, 255, 200), # Cyan elétrico (signo ativo)
    'ring':    (120, 80, 150),      # Violeta médio
    'highlight': (255, 50, 150),    # Rosa magenta (destaques)
}

def rgba(key, a=255):
    c = PAL[key]
    return (*c[:3], a)

# == Dados planetarios =========================================================
PLANETS = [
    ('Mercurio', 'Mer',  0.387,  84.46, 149472.52, 47.9,  3, 'mercury'),
    ('Venus',    'Ven',  0.723, 181.98,  58517.82, 35.0,  4, 'venus'),
    ('Terra',    'Ter',  1.000, 280.46,  36000.77, 29.8,  5, 'earth'),
    ('Marte',    'Mar',  1.524, 355.43,  19140.30, 24.1,  4, 'mars'),
    ('Jupiter',  'Jup',  5.203,  34.33,   3034.91, 13.1,  8, 'jupiter'),
    ('Saturno',  'Sat',  9.537,  50.08,   1222.11,  9.7,  7, 'saturn'),
    ('Urano',    'Ura', 19.19,  313.23,    428.48,  6.8,  5, 'uranus'),
    ('Netuno',   'Net', 30.07,  304.88,    218.49,  5.4,  5, 'neptune'),
]

ASTRO_BODIES = {
    'mercury': 'mercury',           'venus': 'venus',
    'earth':   'earth',             'mars':  'mars',
    'jupiter': 'jupiter',          'saturn': 'saturn',
    'uranus':  'uranus',           'neptune': 'neptune',
}

# == Julian Day ================================================================
def julian_day(dt):
    a = (14 - dt.month) // 12
    y = dt.year + 4800 - a
    m = dt.month + 12 * a - 3
    jdn = dt.day + (153*m+2)//5 + 365*y + y//4 - y//100 + y//400 - 32045
    return jdn + (dt.hour - 12) / 24 + dt.minute / 1440 + dt.second / 86400

now = datetime.datetime.now()
jd  = julian_day(now)
T   = (jd - 2451545.0) / 36525.0

# == Posicoes reais via Astropy (efemérides JPL) ==========================
_t_astro = Time(jd, format='jd')
_real_pos = {}  # ckey → (lon_deg, r_au)
for _pn, _pa, _au, _l0, _lr, _sp, _pr, _ck in PLANETS:
    _bp = get_body_barycentric(ASTRO_BODIES[_ck], _t_astro)
    _bx, _by = _bp.x.to_value('au'), _bp.y.to_value('au')
    _real_pos[_ck] = (math.degrees(math.atan2(_by, _bx)) % 360,
                      math.sqrt(_bx**2 + _by**2))

# Sol geocentrico = oposto heliocentrico da Terra
_slon = (_real_pos['earth'][0] + 180.0) % 360
_csign = int(_slon / 30) % 12

# Lua geocentrica
_mbp = get_body_barycentric('moon', _t_astro)
_ebp = get_body_barycentric('earth', _t_astro)
_moon_lon = math.degrees(math.atan2(
    (_mbp.y - _ebp.y).to_value('au'),
    (_mbp.x - _ebp.x).to_value('au'))) % 360

# == Layout ====================================================================
# == Layout (ajustado para escala 600x300) =====================================
map_w  = int(W * 0.58)           # ~348px
map_cx = map_w // 2
map_cy = H // 2
leg_x  = map_w + 15              # antes: +20

max_r = min(map_w * 0.32, H * 0.32)  # ~111px
auscl = max_r / math.sqrt(30.07)

# Zodíaco proporcional à nova escala
zodiac_inner_r = max_r + 12      # antes: +18
zodiac_outer_r = zodiac_inner_r + 16  # antes: +24


# == Imagens / Layers ==========================================================
img       = Image.new('RGBA', (W, H), (0, 0, 0, 0))
draw      = ImageDraw.Draw(img)
glow_img  = Image.new('RGBA', (W, H), (0, 0, 0, 0))
glow_draw = ImageDraw.Draw(glow_img)
bg_img    = Image.new('RGBA', (W, H), (0, 0, 0, 0))
bg_draw   = ImageDraw.Draw(bg_img)

# == Fontes ====================================================================
def _load_font(size, bold=False):
    v = 'Bold' if bold else 'Regular'
    for base in ['/usr/share/fonts/nerd-fonts/VictorMono/VictorMonoNerdFont-',
                 '/usr/share/fonts/victor-mono/VictorMono-',
                 '/usr/share/fonts/TTF/VictorMono-']:
        try:
            return ImageFont.truetype(base + v + '.ttf', size)
        except Exception:
            pass
    return ImageFont.load_default()

# == Fontes (Reduzidas 2px para escala 600x300) ================================
font_sm    = _load_font(10)       # antes: 12
font_xs    = _load_font(8)        # antes: 10
font_b     = _load_font(11, bold=True)  # antes: 13
font_title = _load_font(9, bold=True)   # antes: 11
font_tiny  = _load_font(7)        # antes: 9

# Fontes Zodíaco (reduzidas proporcionalmente)
try:
    font_zodiac = ImageFont.truetype(
        '/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf', 13)      # antes: 16
    font_zodiac_active = ImageFont.truetype(
        '/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf', 15) # antes: 19
except Exception:
    font_zodiac = font_title
    font_zodiac_active = font_b

# ##############################################################################
# CAMADA 0 -- Fundo Escuro Radial com Fade
# ##############################################################################
bg_max_r = zodiac_outer_r + 30

for ring in range(int(bg_max_r), 0, -1):
    t = ring / bg_max_r
    if t < 0.65:
        alpha = 255
    elif t < 0.88:
        f = (t - 0.65) / 0.23
        alpha = int(255 - 75 * f)
    else:
        f = (t - 0.88) / 0.12
        alpha = int(180 * (1 - f))
    alpha = max(0, min(255, alpha))
    bg_draw.ellipse([map_cx - ring, map_cy - ring,
                     map_cx + ring, map_cy + ring],
                    fill=(*PAL['bg'], alpha))

# ##############################################################################
# CAMADA 0b -- Starfield
# ##############################################################################
_pseed = int(time.time() / 8)
_prng  = random.Random(_pseed)

for _ in range(250):
    sx, sy = _prng.randint(0, W - 1), _prng.randint(0, H - 1)
    dist = math.sqrt((sx - map_cx)**2 + (sy - map_cy)**2)
    if dist < bg_max_r * 0.5:
        br = _prng.randint(25, 100)
    else:
        br = _prng.randint(18, 85)
    if _prng.random() < 0.12:
        br = min(255, br + _prng.randint(60, 150))
    cb = min(255, int(br * _prng.uniform(0.95, 1.35)))
    cg = int(br * _prng.uniform(0.70, 1.0))
    if _prng.random() < 0.10:
        draw.ellipse([sx, sy, sx + 1, sy + 1], fill=(br, cg, cb, br))
    else:
        draw.point((sx, sy), fill=(br, cg, cb, br))

# ##############################################################################
# CAMADA 1 -- Roda Zodiacal
# ##############################################################################
ZODIAC_GLYPHS = '\u2648\u2649\u264a\u264b\u264c\u264d\u264e\u264f\u2650\u2651\u2652\u2653'
ZODIAC_NAMES  = ['Aries','Taurus','Gemini','Cancer','Leo','Virgo',
                 'Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces']

SECTOR_COLORS = [
    (60, 30, 60),
    (45, 20, 50),
]

# 1a. Arcos de setor
for i in range(12):
    start_ang = i * 30
    is_active = (i == _csign)
    sc = SECTOR_COLORS[i % 2]

    for r_step in range(int(zodiac_inner_r), int(zodiac_outer_r) + 1):
        npts = max(60, int(2 * math.pi * r_step / 4))
        for j in range(npts):
            ang_deg = start_ang + 30.0 * j / npts
            if ang_deg < start_ang or ang_deg >= start_ang + 30:
                continue
            ang = math.radians(ang_deg)
            x = map_cx + r_step * math.cos(ang)
            y = map_cy - r_step * math.sin(ang)
            if is_active:
                a = 100
                col = (*PAL['zodiac_active'][:3], a)
            else:
                a = 55 + (15 if i % 2 == 0 else 0)
                col = (*sc, a)
            draw.point((int(x), int(y)), fill=col)

# 1b. Linhas divisorias dos 12 setores
for i in range(12):
    ang = math.radians(i * 30)
    x1 = map_cx + zodiac_inner_r * math.cos(ang)
    y1 = map_cy - zodiac_inner_r * math.sin(ang)
    x2 = map_cx + zodiac_outer_r * math.cos(ang)
    y2 = map_cy - zodiac_outer_r * math.sin(ang)
    draw.line([(x1, y1), (x2, y2)], fill=rgba('zodiac', 80), width=1)

# 1c. Anel interno e externo
npts_circle = 720
for i in range(npts_circle):
    ang = math.radians(360 * i / npts_circle)
    x = map_cx + zodiac_inner_r * math.cos(ang)
    y = map_cy - zodiac_inner_r * math.sin(ang)
    draw.point((int(x), int(y)), fill=rgba('zodiac', 100))
    x2 = map_cx + zodiac_outer_r * math.cos(ang)
    y2 = map_cy - zodiac_outer_r * math.sin(ang)
    draw.point((int(x2), int(y2)), fill=rgba('zodiac', 100))

# 1d. Glifos zodiacais
for i, glyph in enumerate(ZODIAC_GLYPHS):
    ang = math.radians(i * 30 + 15)
    gr = (zodiac_inner_r + zodiac_outer_r) / 2
    gx = map_cx + gr * math.cos(ang)
    gy = map_cy - gr * math.sin(ang)
    if i == _csign:
        glow_draw.ellipse([gx - 20, gy - 20, gx + 20, gy + 20],
                          fill=(*PAL['zodiac_active'], 55))
        draw.text((gx, gy), glyph, fill=(*PAL['zodiac_active'], 255),
                  font=font_zodiac_active, anchor='mm')
    else:
        draw.text((gx, gy), glyph, fill=rgba('zodiac', 160),
                  font=font_zodiac, anchor='mm')

# 1e. Marcador solar na roda
sun_ang = math.radians(_slon)
marker_r = zodiac_inner_r - 4
mx = map_cx + marker_r * math.cos(sun_ang)
my = map_cy - marker_r * math.sin(sun_ang)
tri_size = 5
t_ang1 = sun_ang + math.radians(150)
t_ang2 = sun_ang - math.radians(150)
tx1 = mx + tri_size * math.cos(t_ang1)
ty1 = my - tri_size * math.sin(t_ang1)
tx2 = mx + tri_size * math.cos(t_ang2)
ty2 = my - tri_size * math.sin(t_ang2)
draw.polygon([(mx, my), (tx1, ty1), (tx2, ty2)], fill=rgba('sun', 200))
glow_draw.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=rgba('sun', 40))

# ##############################################################################
# CAMADA 2 -- Orbitas tracejadas
# ##############################################################################
for name, abbr, au, lon0, rate, speed, pr, ckey in PLANETS:
    r = math.sqrt(au) * auscl
    npts = max(200, int(2 * math.pi * r * 3))
    col = rgba('orbit', 30)
    for i in range(npts):
        ang_deg = 360 * i / npts
        if (int(ang_deg) // 15) % 2 == 1:
            continue
        ang = math.radians(ang_deg)
        x = map_cx + r * math.cos(ang)
        y = map_cy - r * math.sin(ang)
        draw.point((int(x), int(y)), fill=col)

# ##############################################################################
# CAMADA 3 -- Cinturao de asteroides
# ##############################################################################
rng = random.Random(int(jd))
for _ in range(500):
    au  = rng.uniform(2.2, 3.2)
    ang = rng.uniform(0, 2 * math.pi)
    r   = math.sqrt(au) * auscl
    x = map_cx + r * math.cos(ang)
    y = map_cy - r * math.sin(ang)
    sz = rng.uniform(0.3, 1.0)
    a  = rng.randint(15, 55)
    col = (*PAL['orbit'][:3], a)
    if sz > 0.6:
        draw.ellipse([x-1, y-1, x+1, y+1], fill=col)
    else:
        draw.point((int(x), int(y)), fill=col)

# ##############################################################################
# CAMADA 4 -- Sol
# ##############################################################################
sun_r = max(8, int(max_r * 0.06))

for gr_val, ga in [(sun_r * 6, 15), (sun_r * 4, 30), (sun_r * 2.5, 60)]:
    gr_val = int(gr_val)
    glow_draw.ellipse([map_cx - gr_val, map_cy - gr_val,
                       map_cx + gr_val, map_cy + gr_val],
                      fill=(*PAL['sun'], ga))

for i in range(16):
    ang = i * math.pi / 8
    r_in  = sun_r + 3
    r_out = sun_r + 10 + (i % 2) * 8
    x1 = map_cx + r_in * math.cos(ang)
    y1 = map_cy + r_in * math.sin(ang)
    x2 = map_cx + r_out * math.cos(ang)
    y2 = map_cy + r_out * math.sin(ang)
    draw.line([(x1, y1), (x2, y2)],
              fill=rgba('sun', 45 + (i % 2) * 30), width=1)

draw.ellipse([map_cx - sun_r, map_cy - sun_r,
              map_cx + sun_r, map_cy + sun_r],
             fill=rgba('sun', 255))
hhr = sun_r // 2
draw.ellipse([map_cx - hhr, map_cy - hhr, map_cx + hhr, map_cy + hhr],
             fill=(255, 230, 180, 180))

# ##############################################################################
# CAMADA 5 -- Planetas
# ##############################################################################
for name, abbr, au, lon0, rate, speed, pr, ckey in PLANETS:
    lon_deg, r_au = _real_pos[ckey]
    lon     = math.radians(lon_deg)
    orb_r   = math.sqrt(r_au) * auscl          # distancia real
    px      = map_cx + orb_r * math.cos(lon)
    py      = map_cy - orb_r * math.sin(lon)

    for t in range(1, 6):
        tl = math.radians(lon_deg - t * 6)
        tx = map_cx + orb_r * math.cos(tl)
        ty = map_cy - orb_r * math.sin(tl)
        tr = max(1, pr * (1 - t * 0.15))
        ta = max(10, 120 - t * 22)
        col = rgba(ckey, ta)
        draw.ellipse([tx - tr, ty - tr, tx + tr, ty + tr], fill=col)

    halo_r = pr * 4
    glow_draw.ellipse([px - halo_r, py - halo_r, px + halo_r, py + halo_r],
                      fill=rgba(ckey, 40))

    draw.ellipse([px - pr, py - pr, px + pr, py + pr], fill=rgba(ckey, 255))
    draw.ellipse([px - pr, py - pr, px + pr, py + pr],
                 outline=rgba(ckey, 100), width=1)

    if ckey == 'saturn':
        ring_w  = pr * 2.2
        ring_h  = pr * 0.7
        draw.ellipse([px - ring_w, py - ring_h, px + ring_w, py + ring_h],
                     outline=rgba('saturn', 140), width=1)
        ring_w2 = pr * 3.0
        ring_h2 = pr * 0.9
        draw.ellipse([px - ring_w2, py - ring_h2, px + ring_w2, py + ring_h2],
                     outline=rgba('saturn', 70), width=1)

    lx = px + pr + 5
    ly_label = py - 6
    if lx + 20 > map_w:
        lx = px - pr - 22
    draw.text((lx, ly_label), abbr, fill=rgba(ckey, 180), font=font_xs)

# ##############################################################################
# CAMADA 5b -- Cosmic Dust & Comets
# ##############################################################################
for _ in range(10):
    dx, dy = _prng.randint(5, map_w - 5), _prng.randint(5, H - 5)
    dr = _prng.randint(20, 60)
    da = _prng.randint(4, 14)
    dc = _prng.choice([PAL['orbit'][:3], PAL['mars'][:3],
                        PAL['sun'][:3], PAL['neptune'][:3]])
    glow_draw.ellipse([dx - dr, dy - dr, dx + dr, dy + dr], fill=(*dc, da))

for _ in range(_prng.randint(1, 3)):
    cx, cy = _prng.randint(0, map_w), _prng.randint(0, H)
    cang = _prng.uniform(0, 2 * math.pi)
    clen = _prng.randint(20, 65)
    ca   = _prng.randint(20, 50)
    cex  = int(cx + clen * math.cos(cang))
    cey  = int(cy + clen * math.sin(cang))
    draw.line([(cx, cy), (cex, cey)],
              fill=(*PAL['orbit'][:3], ca), width=1)
    for t in range(4):
        f_val = 1 + (t + 1) * 0.25
        ttx = int(cx + clen * f_val * math.cos(cang))
        tty = int(cy + clen * f_val * math.sin(cang))
        draw.point((ttx, tty), fill=(*PAL['text'][:3], max(5, ca - t * 12)))
    draw.ellipse([cx - 1, cy - 1, cx + 1, cy + 1],
                 fill=(*PAL['text'][:3], min(255, ca + 50)))

# ##############################################################################
# CAMADA 6 -- Legenda lateral
# ##############################################################################
ZODIAC_ABBR = ['Ari','Tau','Gem','Can','Leo','Vir',
               'Lib','Sco','Sag','Cap','Aqu','Pis']

def _zodiac_pos(lon_deg):
    lon = lon_deg % 360
    return ZODIAC_ABBR[int(lon / 30)], lon % 30

_sun_ecl = _slon

ly = 8
draw.text((leg_x, ly), 'PLANETAE', fill=rgba('label', 230), font=font_b)
ly += 18

# Cabeçalhos da legenda (posições ajustadas para largura menor)
draw.text((leg_x + 15, ly - 2), 'Nome', fill=rgba('text', 80), font=font_xs)
draw.text((leg_x + 85, ly - 2), 'km/s', fill=rgba('text', 60), font=font_xs)
draw.text((leg_x + 130, ly - 2), 'Signo', fill=rgba('text', 60), font=font_xs)
ly += 11
draw.line([(leg_x, ly), (leg_x + 180, ly)], fill=rgba('dim', 60), width=1)
ly += 6

sun_sign, sun_deg = _zodiac_pos(_sun_ecl)
draw.ellipse([leg_x + 2, ly, leg_x + 10, ly + 8], fill=rgba('sun', 255))
draw.text((leg_x + 15, ly - 2), 'Sol', fill=rgba('sun', 220), font=font_sm)
draw.text((leg_x + 85, ly - 2), '  --', fill=rgba('text', 80), font=font_xs)
draw.text((leg_x + 130, ly - 2), f'{sun_sign} {sun_deg:4.0f}\u00b0',
          fill=rgba('label', 180), font=font_xs)
ly += 16

moon_sign, moon_deg = _zodiac_pos(_moon_lon)
draw.ellipse([leg_x + 3, ly + 1, leg_x + 9, ly + 7],
             fill=(194, 192, 194, 255))
draw.text((leg_x + 18, ly - 2), 'Lua', fill=(194, 192, 194, 220),
          font=font_sm)
draw.text((leg_x + 120, ly - 2), '  1.0', fill=rgba('text', 120),
          font=font_xs)
draw.text((leg_x + 175, ly - 2), f'{moon_sign} {moon_deg:4.0f}\u00b0',
          fill=rgba('label', 180), font=font_xs)
ly += 16

draw.line([(leg_x + 5, ly), (leg_x + 175, ly)],
          fill=rgba('dim', 30), width=1)
ly += 5

for name, abbr, au, lon0, rate, speed, pr, ckey in PLANETS:
    p_lon = _real_pos[ckey][0]
    p_sign, p_deg = _zodiac_pos(p_lon)
    draw.ellipse([leg_x + 3, ly + 1, leg_x + 9, ly + 7],
                 fill=rgba(ckey, 255))
    draw.text((leg_x + 18, ly - 2), name, fill=rgba(ckey, 210), font=font_sm)
    draw.text((leg_x + 120, ly - 2), f'{speed:5.1f}',
              fill=rgba('text', 120), font=font_xs)
    draw.text((leg_x + 175, ly - 2), f'{p_sign} {p_deg:4.0f}\u00b0',
              fill=rgba('label', 180), font=font_xs)
    ly += 16
    if ckey == 'mars':
        draw.line([(leg_x + 5, ly + 1), (leg_x + 175, ly + 1)],
                  fill=rgba('dim', 40), width=1)
        draw.text((leg_x + 25, ly + 4), '~ asteroides ~',
                  fill=rgba('dim', 100), font=font_xs)
        ly += 18

# Signo ativo na legenda
ly += 10
draw.line([(leg_x, ly), (leg_x + 180, ly)], fill=rgba('dim', 40), width=1)
ly += 8
sign_name = ZODIAC_NAMES[_csign]
sign_glyph = ZODIAC_GLYPHS[_csign]
draw.text((leg_x, ly), sign_glyph, fill=rgba('zodiac_active', 255),
          font=font_zodiac_active)
draw.text((leg_x + 28, ly + 2), f'Sol em {sign_name}',
          fill=rgba('zodiac_active', 200), font=font_sm)
draw.text((leg_x + 28, ly + 18), f'{sun_deg:.1f}\u00b0 \u2014 {ZODIAC_ABBR[_csign]}',
          fill=rgba('text', 140), font=font_xs)

# ##############################################################################
# CAMADA 7 -- Composicao final
# ##############################################################################
glow_blurred = glow_img.filter(ImageFilter.GaussianBlur(radius=8))
final = Image.alpha_composite(bg_img, glow_blurred)
final = Image.alpha_composite(final, img)

out = '/tmp/goetia_solar.png'
final.save(out)
