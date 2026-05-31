#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# ◆ SOLAR INFO — Signo solar atual com graus ◆
# ═══════════════════════════════════════════════════════════════════════════

python3 -c "
import math
import datetime

now = datetime.datetime.now()
jd = (now - datetime.datetime(2000,1,1,12,0)).total_seconds() / 86400.0
T = jd / 36525.0
L = (280.460 + 36000.77 * T) % 360
g = math.radians((357.528 + 0.9856003 * T) % 360)
lon = (L + 1.915 * math.sin(g) + 0.020 * math.sin(2*g)) % 360

signs = ['Aries','Taurus','Gemini','Cancer','Leo','Virgo','Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces']
sign = signs[int(lon/30)]
print(f'Sol em {sign} · {lon:.1f}°')
"
