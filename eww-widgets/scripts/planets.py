#!/usr/bin/env python3
"""Posição dos planetas no zodíaco — Tecno-Goetia
Usa ephem se instalado; caso contrário, usa longitudes médias (J2000).
Para instalar: pip install ephem
"""
import math
from datetime import datetime, timezone

ZODIAC_SYM = ['Ari','Tau','Gem','Can','Leo','Vir','Lib','Sco','Sag','Cap','Aqu','Pis']

def sign_and_deg(lon):
    lon = lon % 360
    if lon < 0: lon += 360
    return ZODIAC_SYM[int(lon / 30)], lon % 30

def julian_day(dt):
    a = (14 - dt.month) // 12
    y = dt.year + 4800 - a
    m = dt.month + 12 * a - 3
    jdn = dt.day + (153*m+2)//5 + 365*y + y//4 - y//100 + y//400 - 32045
    return jdn + (dt.hour - 12) / 24.0 + dt.minute / 1440.0 + dt.second / 86400.0

try:
    import ephem
    now = ephem.now()
    bodies = [
        ('Sol',  ephem.Sun()),
        ('Lua',  ephem.Moon()),
        ('Mer',  ephem.Mercury()),
        ('Ven',  ephem.Venus()),
        ('Mar',  ephem.Mars()),
        ('Jup',  ephem.Jupiter()),
        ('Sat',  ephem.Saturn()),
        ('Ura',  ephem.Uranus()),
        ('Net',  ephem.Neptune()),
    ]
    for name, body in bodies:
        body.compute(now)
        ecl  = ephem.Ecliptic(body, epoch=now)
        lon  = math.degrees(float(ecl.lon))
        s, d = sign_and_deg(lon)
        print(f"  {name:<4} {s:<3}  {d:3.0f}°")

except ImportError:
    # Fallback: longitudes médias (boa aproximação para meses/anos)
    now = datetime.now(timezone.utc)
    jd  = julian_day(now)
    T   = (jd - 2451545.0) / 36525.0  # séculos desde J2000

    bodies = [
        ('Sol',  280.46 + 36000.77   * T),
        ('Lua',  218.32 + 481267.88  * T),
        ('Mer',   84.46 + 149472.52  * T),
        ('Ven',  181.98 +  58517.82  * T),
        ('Mar',  355.43 +  19140.30  * T),
        ('Jup',   34.33 +   3034.91  * T),
        ('Sat',   50.08 +   1222.11  * T),
        ('Ura',  313.23 +    428.48  * T),
        ('Net',  304.88 +    218.49  * T),
    ]
    for name, lon in bodies:
        s, d = sign_and_deg(lon)
        print(f"  {name:<4} {s:<3}  {d:3.0f}°")
