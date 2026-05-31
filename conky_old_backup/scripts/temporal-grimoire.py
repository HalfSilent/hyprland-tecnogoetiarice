#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""temporal-grimoire.py — Calendário, Clima e Rituais Goéticos

TEMPORARIS GOETIA — "O Tempo segundo os Mistérios"

Integra:
- Calendário mensal com fases lunares
- Previsão do tempo (wttr.in)
- Aspectos astrológicos simplificados
- Horas planetárias (sistema Chaldeu)
- Recomendações de rituais baseadas em múltiplos fatores

Baseado em:
- Liber 777 (Aleister Crowley)
- Ars Goetia (Lesser Key of Solomon)
- Astrologia Hermética tradicional
- Magia natural (clima, ciclos lunares)

Author: TecnoGoetia Project
Version: 1.0.0
"""

import calendar
import datetime
import math
import subprocess
import sys
from datetime import timezone
from PIL import Image, ImageDraw, ImageFont

# Importar cálculos astronômicos precisos
try:
    from astro_core import get_lunar_data, get_planet_positions, get_current_planetary_hour, get_planetary_hours
    ASTRO_CORE_AVAILABLE = True
except ImportError:
    ASTRO_CORE_AVAILABLE = False
    get_lunar_data = None
    get_planet_positions = None
    get_current_planetary_hour = None
    get_planetary_hours = None

# ═══════════════════════════════════════════════════════════════════════════════
# CONSTANTES ASTRONÔMICAS (fallback)
# ═══════════════════════════════════════════════════════════════════════════════

SYNODIC_MONTH = 29.530588861
REF_NEW_MOON = datetime.datetime(2000, 1, 6, 18, 14, tzinfo=timezone.utc)

# Horas planetárias (ordem Chaldeia: Saturno, Júpiter, Marte, Sol, Vênus, Mercúrio, Lua)
PLANETARY_ORDER = ['Saturn', 'Jupiter', 'Mars', 'Sun', 'Venus', 'Mercury', 'Moon']
# Cores por elemento para os dias da semana (formato Conky)
ELEMENT_COLORS = {
    'Sun': '${color4}',      # Sol = Fogo = Âmbar/Dourado
    'Moon': '${color1}',     # Lua = Água = Cyan/Azul
    'Mars': '${color6}',     # Marte = Fogo = Vermelho
    'Mercury': '${color3}',  # Mercúrio = Ar = Névoa/Cinza
    'Jupiter': '${color5}',  # Júpiter = Ar = Roxo
    'Venus': '${color7}',    # Vênus = Água = Azul claro
    'Saturn': '${color2}',   # Saturno = Terra = Carmesim
}

# Símbolos planetários usando TEXTO ASCII (garantia de renderização)
PLANETARY_GLYPHS = {
    'Saturn': '[Sat]',    # Saturno
    'Jupiter': '[Jup]',   # Júpiter
    'Mars': '[Mar]',      # Marte
    'Sun': '[Sol]',       # Sol
    'Venus': '[Ven]',     # Vênus
    'Mercury': '[Mer]',   # Mercúrio
    'Moon': '[Lua]',      # Lua
}

# Nomes dos planetas em português
PLANETARY_NAMES_PT = {
    'Saturn': 'Saturno',
    'Jupiter': 'Júpiter',
    'Mars': 'Marte',
    'Sun': 'Sol',
    'Venus': 'Vênus',
    'Mercury': 'Mercúrio',
    'Moon': 'Lua',
}

# Símbolos para rituais e elementos (ASCII simples)
RITUAL_SYMBOLS = {
    'do': '>>',     # Seta para "fazer"
    'avoid': 'XX',  # X para "evitar"
    'fire': '[F]',  # Fogo
    'water': '[A]', # Água
    'air': '[Ar]',  # Ar
    'earth': '[T]', # Terra
}

# Símbolos de clima (Unicode)
WEATHER_SYMBOLS = {
    'clear': '[Sol]',
    'cloudy': '[Nuv]',
    'rain': '[Chv]',
    'storm': '[Tst]',
    'fog': '[Nev]',
    'snow': '[Nev]',
}

# Cores dos elementos para highlight do dia (CORES BRILHANTES para SwayFX)
# Usando códigos hex diretos para máximo brilho
DAY_ELEMENT_COLOR = {
    0: '${color1}',      # Segunda = Lua = Água = Cyan
    1: '${color6}',      # Terça = Marte = Fogo = Vermelho
    2: '${color3}',      # Quarta = Mercúrio = Ar = Névoa
    3: '${color4}',      # Quinta = Júpiter = Fogo = Âmbar
    4: '${color7}',      # Sexta = Vênus = Água = Azul claro
    5: '${color2}',      # Sábado = Saturno = Terra = Carmesim
    6: '${color4}',      # Domingo = Sol = Fogo = Âmbar
}

# Cores brilhantes para efeito glow (formato Conky com hex)
DAY_ELEMENT_GLOW = {
    0: '${color #00ffff}',   # Água/Lua - Cyan brilhante
    1: '${color #ff3333}',   # Fogo/Marte - Vermelho brilhante  
    2: '${color #ffff99}',   # Ar/Mercúrio - Amarelo brilhante
    3: '${color #ffaa00}',   # Fogo/Júpiter - Laranja brilhante
    4: '${color #66ccff}',   # Água/Vênus - Azul claro brilhante
    5: '${color #cc6666}',   # Terra/Saturno - Marrom avermelhado
    6: '${color #ffcc00}',   # Fogo/Sol - Dourado brilhante
}

# ═══════════════════════════════════════════════════════════════════════════════
# CORRESPONDÊNCIAS MÁGICAS (Crowley, Goetia, Tradição)
# ═══════════════════════════════════════════════════════════════════════════════

RITUAL_CORRESPONDENCES = {
    'weather': {
        'clear': {
            'rituals': ['Invocação solar', 'Consagração de tools', 'Rituais de clareza'],
            'avoid': ['Trabalhos de ocultação'],
            'incense': ['Sândalo', 'Olíbano'],
            'color': '#FFD700',
        },
        'cloudy': {
            'rituals': ['Adivinhação', 'Trabalhos psíquicos', 'Meditação', 'Sonhos lúcidos'],
            'avoid': ['Manifestação material'],
            'incense': ['Arruda', 'Alecrim'],
            'color': '#808080',
        },
        'rain': {
            'rituals': ['Purificação', 'Cura emocional', 'Lágrimas de liberação', 'Renovação'],
            'avoid': ['Rituais de fogo'],
            'incense': ['Mirra', 'Eucalipto'],
            'color': '#4A90E2',
        },
        'storm': {
            'rituals': ['Invocação de poder', 'Banimento forte', 'Carga de sigilos', 'Transformação'],
            'avoid': ['Rituais de amor', 'Conciliação'],
            'incense': ['Dragão\'s Blood', 'Pimenta'],
            'color': '#8B00FF',
        },
        'fog': {
            'rituals': ['Ilusão', 'Sigilos ocultos', 'Trabalhos de neblina', 'Confusão'],
            'avoid': ['Verdade', 'Clareza'],
            'incense': ['Almíscar', 'Lótus'],
            'color': '#696969',
        },
    },
    'planetary_hour': {
        'Saturn': {
            'rituals': ['Banimento', 'Encerramentos', 'Karma', 'Proteção estrutural', 'Limitação'],
            'powers': ['Tempo', 'Morte', 'Disciplina', 'Ocultismo'],
            'goetic': 'Agares, Belial',
        },
        'Jupiter': {
            'rituals': ['Expansão', 'Riqueza', 'Justiça', 'Sabedoria', 'Proteção real'],
            'powers': ['Abundância', 'Autoridade', 'Espiritualidade'],
            'goetic': 'Bune, Astaroth',
        },
        'Mars': {
            'rituals': ['Proteção', 'Coragem', 'Guerra espiritual', 'Força', 'Vitória'],
            'powers': ['Conflito', 'Passion', 'Vontade'],
            'goetic': 'Barbatos, Bune',
        },
        'Sun': {
            'rituals': ['Sucesso', 'Visibilidade', 'Autoridade', 'Vitalidade', 'Cura'],
            'powers': ['Vida', 'Consciência', 'Ego'],
            'goetic': 'Paimon, Belial',
        },
        'Venus': {
            'rituals': ['Amor', 'Beleza', 'Arte', 'Harmonia', 'Atração', 'Luxúria'],
            'powers': ['Desejo', 'Prazer', 'Criatividade'],
            'goetic': 'Vual, Gremory',
        },
        'Mercury': {
            'rituals': ['Comunicação', 'Escrita', 'Comércio', 'Viagens', 'Magia', 'Engano'],
            'powers': ['Inteligência', 'Velocidade', 'Adaptação'],
            'goetic': 'Stolas, Bune',
        },
        'Moon': {
            'rituals': ['Intuição', 'Sonhos', 'Fertilidade', 'Ciclos', 'Psiquismo', 'Ilusão'],
            'powers': ['Emoção', 'Subconsciente', 'Fluxo'],
            'goetic': 'Phoenix, Astaroth',
        },
    },
    'moon_phase': {
        'new': {
            'rituals': ['Iniciações', 'Banimentos', 'Introspecção', 'Semeadura de intenções'],
            'powers': ['Começo', 'Potencial', 'Mistério'],
            'goetic': 'Agares (Dux #2)',
        },
        'waxing': {
            'rituals': ['Atração', 'Crescimento', 'Manifestação', 'Construção', 'Ganho'],
            'powers': ['Expansão', 'Desenvolvimento'],
            'goetic': 'Bune (Duque #26)',
        },
        'full': {
            'rituals': ['Poder máximo', 'Invocação', 'Gratidão', 'Culminação', 'Celebração'],
            'powers': ['Plenitude', 'Realização', 'Claridade'],
            'goetic': 'Astaroth (Grande Duque #29)',
        },
        'waning': {
            'rituals': ['Liberação', 'Banimento', 'Cura', 'Descanso', 'Eliminação'],
            'powers': ['Soltar', 'Purificar', 'Renovar'],
            'goetic': 'Andromalius (Grande Conde #72)',
        },
    },
}

# ═══════════════════════════════════════════════════════════════════════════════
# CÁLCULOS ASTRONÔMICOS
# ═══════════════════════════════════════════════════════════════════════════════

def calculate_lunar_phase():
    """Calcula a fase lunar atual usando dados precisos do astro_core."""
    if ASTRO_CORE_AVAILABLE and get_lunar_data is not None:
        try:
            data = get_lunar_data()
            return {
                'phase': data['phase_key'].split('_')[0] if '_' in data['phase_key'] else data['phase_key'],
                'name': data['phase_name'],
                'age': data['age_days'],
                'illumination': data['illumination'],
            }
        except Exception:
            pass
    
    # Fallback
    now = datetime.datetime.now(timezone.utc)
    diff = (now - REF_NEW_MOON).total_seconds()
    cycles = diff / (SYNODIC_MONTH * 86400)
    current_cycle = cycles % 1
    age_days = current_cycle * SYNODIC_MONTH
    illumination = (1 - math.cos(current_cycle * 2 * math.pi)) / 2 * 100
    
    if current_cycle < 0.02:
        phase = 'new'
        name = 'LUA NOVA'
    elif current_cycle < 0.24:
        phase = 'waxing'
        name = 'CRESCENTE'
    elif current_cycle < 0.26:
        phase = 'waxing'
        name = 'QUARTO CRESCENTE'
    elif current_cycle < 0.49:
        phase = 'waxing'
        name = 'GIBOSA CRESCENTE'
    elif current_cycle < 0.51:
        phase = 'full'
        name = 'LUA CHEIA'
    elif current_cycle < 0.74:
        phase = 'waning'
        name = 'GIBOSA MINGUANTE'
    elif current_cycle < 0.76:
        phase = 'waning'
        name = 'QUARTO MINGUANTE'
    else:
        phase = 'waning'
        name = 'MINGUANTE'
    
    return {
        'phase': phase,
        'name': name,
        'age': age_days,
        'illumination': illumination,
    }

def get_planetary_hours_fallback():
    """Calcula as horas planetárias do dia (fallback)."""
    now = datetime.datetime.now()
    weekday = now.weekday()
    
    day_rulers = ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn']
    day_ruler = day_rulers[(weekday + 1) % 7]
    
    ruler_idx = PLANETARY_ORDER.index(day_ruler)
    
    hours = []
    for i in range(24):
        planet_idx = (ruler_idx + i) % 7
        hours.append({
            'hour': i,
            'planet': PLANETARY_ORDER[planet_idx],
            'glyph': PLANETARY_GLYPHS[PLANETARY_ORDER[planet_idx]],
        })
    
    return hours

def get_current_planetary_hour_fallback():
    """Retorna a hora planetária atual (fallback)."""
    now = datetime.datetime.now()
    hour = now.hour
    hours = get_planetary_hours_fallback()
    return hours[hour]

# Usar versões precisas quando disponíveis
def get_planetary_hours():
    if ASTRO_CORE_AVAILABLE and get_planetary_hours is not None:
        try:
            from astro_core import get_planetary_hours as _get_hours
            hours = _get_hours()
            # Adicionar glyphs
            for h in hours:
                h['glyph'] = PLANETARY_GLYPHS.get(h['planet'], '?')
            return hours
        except Exception:
            pass
    return get_planetary_hours_fallback()

def get_current_planetary_hour():
    if ASTRO_CORE_AVAILABLE and get_current_planetary_hour is not None:
        try:
            from astro_core import get_current_planetary_hour as _get_hour
            hour = _get_hour()
            hour['glyph'] = PLANETARY_GLYPHS.get(hour['planet'], '?')
            return hour
        except Exception:
            pass
    return get_current_planetary_hour_fallback()

# ═══════════════════════════════════════════════════════════════════════════════
# CLIMA (wttr.in)
# ═══════════════════════════════════════════════════════════════════════════════

def get_weather_simple():
    """
    Obtém clima via wttr.in (gratuito, sem API key).
    Retorna dict com dados simplificados.
    """
    try:
        # Comando wttr.in simplificado
        result = subprocess.run(
            ['curl', '-s', 'wttr.in/Salvador,BR?format=%C|%t|%f|%h|%w|%P'],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if result.returncode == 0 and '|' in result.stdout:
            parts = result.stdout.strip().split('|')
            return {
                'condition': parts[0] if len(parts) > 0 else 'Unknown',
                'temp': parts[1] if len(parts) > 1 else '--',
                'feels_like': parts[2] if len(parts) > 2 else '--',
                'humidity': parts[3] if len(parts) > 3 else '--',
                'wind': parts[4] if len(parts) > 4 else '--',
                'pressure': parts[5] if len(parts) > 5 else '--',
            }
    except Exception:
        pass
    
    # Fallback
    return {
        'condition': 'Parc. nublado',
        'temp': '27°C',
        'feels_like': '31°C',
        'humidity': '78%',
        'wind': '14km/h L',
        'pressure': '1012hPa',
    }

def get_weather_emoji(condition):
    """Converte condição para símbolo Unicode monocromático."""
    condition = condition.lower()
    
    if 'sun' in condition or 'clear' in condition:
        return WEATHER_SYMBOLS['clear'], 'clear'
    elif 'cloud' in condition or 'overcast' in condition:
        return WEATHER_SYMBOLS['cloudy'], 'cloudy'
    elif 'rain' in condition or 'drizzle' in condition or 'patchy' in condition:
        return WEATHER_SYMBOLS['rain'], 'rain'
    elif 'storm' in condition or 'thunder' in condition:
        return WEATHER_SYMBOLS['storm'], 'storm'
    elif 'fog' in condition or 'mist' in condition:
        return WEATHER_SYMBOLS['fog'], 'fog'
    elif 'snow' in condition:
        return WEATHER_SYMBOLS['snow'], 'snow'
    else:
        return WEATHER_SYMBOLS['cloudy'], 'cloudy'

# ═══════════════════════════════════════════════════════════════════════════════
# RECOMENDAÇÕES DE RITUAIS
# ═══════════════════════════════════════════════════════════════════════════════

def get_ritual_recommendations():
    """Gera recomendações de rituais baseadas em múltiplos fatores."""
    weather = get_weather_simple()
    weather_emoji, weather_key = get_weather_emoji(weather['condition'])
    lunar = calculate_lunar_phase()
    current_hour = get_current_planetary_hour()
    
    # Coletar recomendações
    rituals = []
    avoid = []
    
    # Clima
    weather_data = RITUAL_CORRESPONDENCES['weather'].get(weather_key, {})
    rituals.extend(weather_data.get('rituals', [])[:2])
    avoid.extend(weather_data.get('avoid', [])[:1])
    
    # Hora planetária
    hour_data = RITUAL_CORRESPONDENCES['planetary_hour'].get(current_hour['planet'], {})
    rituals.extend(hour_data.get('rituals', [])[:2])
    
    # Fase lunar
    moon_data = RITUAL_CORRESPONDENCES['moon_phase'].get(lunar['phase'], {})
    rituals.extend(moon_data.get('rituals', [])[:2])
    
    # Remover duplicatas mantendo ordem
    seen = set()
    unique_rituals = []
    for r in rituals:
        if r not in seen:
            seen.add(r)
            unique_rituals.append(r)
    
    return {
        'do': unique_rituals[:3],
        'avoid': avoid[:2],
        'hour': current_hour,
        'moon': lunar,
        'weather': weather,
        'weather_emoji': weather_emoji,
    }

# ═══════════════════════════════════════════════════════════════════════════════
# CALENDÁRIO COM RENDERIZAÇÃO PILLOW (Alinhamento Perfeito)
# ═══════════════════════════════════════════════════════════════════════════════

# Cores dos elementos (RGB) para o calendário Pillow
ELEMENT_COLORS_RGB = {
    0: (0, 212, 170),    # Segunda = Lua = Água = Cyan
    1: (255, 107, 107),  # Terça = Marte = Fogo = Vermelho
    2: (194, 192, 194),  # Quarta = Mercúrio = Ar = Névoa
    3: (255, 204, 0),    # Quinta = Júpiter = Fogo = Âmbar
    4: (102, 204, 255),  # Sexta = Vênus = Água = Azul claro
    5: (196, 84, 90),    # Sábado = Saturno = Terra = Carmesim
    6: (255, 159, 90),   # Domingo = Sol = Fogo = Laranja
}

def render_calendar_image(output_path='/tmp/goetia_calendar.png'):
    """
    Renderiza o calendário como imagem PNG usando Pillow.
    Garante alinhamento perfeito e caracteres renderizados corretamente.
    """
    now = datetime.datetime.now()
    year, month = now.year, now.month
    today = now.day
    weekday_today = now.weekday()
    
    # Dimensões compactas (aumentado para caber mês + linha + dias)
    IMG_W, IMG_H = 360, 155
    
    # Cores tema
    BG_COLOR = (10, 5, 8)           # Fundo escuro
    TEXT_COLOR = (194, 192, 194)    # Névoa
    HEADER_COLOR = (168, 85, 247)   # Violeta
    
    # Criar imagem
    img = Image.new('RGBA', (IMG_W, IMG_H), (*BG_COLOR, 255))
    draw = ImageDraw.Draw(img)
    
    # Carregar fonte
    try:
        font = ImageFont.truetype('/usr/share/fonts/nerd-fonts/VictorMono/VictorMonoNerdFont-Regular.ttf', 11)
        font_bold = ImageFont.truetype('/usr/share/fonts/nerd-fonts/VictorMono/VictorMonoNerdFont-Bold.ttf', 11)
    except:
        try:
            font = ImageFont.truetype('/usr/share/fonts/TTF/VictorMono-Regular.ttf', 11)
            font_bold = ImageFont.truetype('/usr/share/fonts/TTF/VictorMono-Bold.ttf', 11)
        except:
            font = ImageFont.load_default()
            font_bold = font
    
    # Calendário
    cal = calendar.Calendar()
    month_days = cal.monthdayscalendar(year, month)
    
    # Nomes dos meses em português
    month_names = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho',
                   'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro']
    month_name = month_names[month - 1]
    
    # Layout reorganizado:
    # 1. Mês (topo)
    # 2. Linha divisória
    # 3. Dias da semana (Se Te Qu...)
    # 4. Números dos dias
    
    start_x = 18
    col_width = 48
    row_height = 17
    
    # 1. Desenhar nome do mês no topo
    month_text = f'{month_name} {year}'
    bbox = draw.textbbox((0, 0), month_text, font=font_bold)
    text_w = bbox[2] - bbox[0]
    month_x = (IMG_W - text_w) // 2
    draw.text((month_x, 4), month_text, fill=(255, 204, 0), font=font_bold)  # Âmbar brilhante
    
    # 2. Linha divisória ABAIXO do mês
    line_y = 20
    draw.line([(start_x, line_y), (start_x + 7 * col_width - 14, line_y)], 
              fill=(196, 84, 90, 200), width=1)  # Linha carmesim
    
    # 3. Nomes dos dias (abreviados) - ABAIXO da linha
    day_names = ['Se', 'Te', 'Qu', 'Qu', 'Se', 'Sa', 'Do']
    header_y = 26  # Abaixo da linha
    
    for i, name in enumerate(day_names):
        x = start_x + i * col_width
        bbox = draw.textbbox((0, 0), name, font=font)
        text_w = bbox[2] - bbox[0]
        centered_x = x + (col_width - text_w) // 2 - 5
        draw.text((centered_x, header_y), name, fill=HEADER_COLOR, font=font)
    
    # 4. Desenhar dias (números)
    for week_idx, week in enumerate(month_days):
        y = header_y + 20 + week_idx * row_height
        for day_idx, day in enumerate(week):
            col_x = start_x + day_idx * col_width
            
            if day == 0:
                continue
            
            # Centralizar o número na coluna
            day_str = str(day)
            bbox = draw.textbbox((0, 0), day_str, font=font)
            text_w = bbox[2] - bbox[0]
            x = col_x + (col_width - text_w) // 2 - 5
            
            if day == today:
                # Dia atual com BRILHO elemental mais pronunciado
                glow_color = ELEMENT_COLORS_RGB.get(weekday_today, (255, 204, 0))
                
                # Desenhar círculo de fundo brilhante (efeito glow mais forte)
                bbox_bold = draw.textbbox((0, 0), day_str, font=font_bold)
                text_w_bold = bbox_bold[2] - bbox_bold[0]
                text_h_bold = bbox_bold[3] - bbox_bold[1]
                
                # Círculo de destaque
                circle_x = x + text_w_bold // 2
                circle_y = y + text_h_bold // 2
                
                # Glow externo mais pronunciado
                for radius in [14, 11, 8, 5]:
                    alpha = int(100 - (14 - radius) * 15)
                    draw.ellipse([circle_x - radius, circle_y - radius,
                                  circle_x + radius, circle_y + radius],
                                 fill=(*glow_color, alpha))
                
                # Texto em cor brilhante com fonte bold
                draw.text((x, y), day_str, fill=(255, 255, 255), font=font_bold)
            else:
                # Dias normais
                draw.text((x, y), day_str, fill=TEXT_COLOR, font=font)
    
    img.save(output_path)
    return output_path

def generate_calendar():
    """Gera calendário mensal em formato texto (fallback)."""
    now = datetime.datetime.now()
    year, month = now.year, now.month
    today = now.day
    weekday_today = now.weekday()
    
    cal = calendar.Calendar()
    month_days = cal.monthdayscalendar(year, month)
    
    day_names = ['Se', 'Te', 'Qu', 'Qu', 'Se', 'Sa', 'Do']
    
    lines = []
    lines.append(' '.join(day_names))
    
    for week in month_days:
        week_str = ''
        for i, day in enumerate(week):
            if day == 0:
                week_str += '   '
            elif day == today:
                glow_color = DAY_ELEMENT_GLOW.get(weekday_today, '${color #ffcc00}')
                week_str += f'{glow_color}{day:>2}${{color3}} '
            else:
                week_str += f'{day:>2} '
        lines.append(week_str.rstrip())
    
    return '\n'.join(lines)

# ═══════════════════════════════════════════════════════════════════════════════
# ASPECTOS ASTROLÓGICOS (Simplificado)
# ═══════════════════════════════════════════════════════════════════════════════

def get_astrological_aspects():
    """
    Retorna aspectos astrológicos simplificados.
    Em uma implementação completa, usaria skyfield ou efemérides.
    """
    now = datetime.datetime.now()
    day = now.day
    
    # Simplificação: posições baseadas em aproximação
    # Sol: ~1 signo por mês
    sun_signs = ['[Aries]', '[Taurus]', '[Gemini]', '[Cancer]', '[Leo]', '[Virgo]',
                 '[Libra]', '[Scorpio]', '[Sagittarius]', '[Capricorn]', '[Aquarius]', '[Pisces]']
    sun_sign = sun_signs[(now.month - 1) % 12]
    
    # Lua: ~2.5 dias por signo
    moon_idx = (day // 2.5) % 12
    moon_signs = ['[Libra]', '[Scorpio]', '[Sagittarius]', '[Capricorn]', '[Aquarius]', '[Pisces]',
                  '[Aries]', '[Taurus]', '[Gemini]', '[Cancer]', '[Leo]', '[Virgo]']
    moon_sign = moon_signs[int(moon_idx)]
    
    # Aspectos aleatórios do dia (simplificado) - usando símbolos compatíveis
    aspects = [
        ('(Mars)', '[square]', '(Saturn)', 'Tensão'),
        ('(Jupiter)', '[trine]', '(Venus)', 'Harmonia'),
        ('(Sun)', '[conj]', '(Mercury)', 'Conjunção'),
    ]
    
    return {
        'sun': sun_sign,
        'moon': moon_sign,
        'aspects': aspects,
    }

# ═══════════════════════════════════════════════════════════════════════════════
# INTERFACE CLI
# ═══════════════════════════════════════════════════════════════════════════════

def main():
    """Interface de linha de comando para conky."""
    if len(sys.argv) < 2:
        print("Uso: temporal-grimoire.py <comando>")
        print("Comandos: calendar, weather, aspects, hours, rituals, all")
        return
    
    cmd = sys.argv[1]
    
    if cmd == 'calendar':
        print(generate_calendar())
    
    elif cmd == 'calendar_render':
        render_calendar_image()
        print('/tmp/goetia_calendar.png')
    
    elif cmd == 'weather':
        w = get_weather_simple()
        emoji, _ = get_weather_emoji(w['condition'])
        print(f"{emoji} {w['condition']}")
    
    elif cmd == 'temp':
        w = get_weather_simple()
        print(f"{w['temp']} ({w['feels_like']})")
    
    elif cmd == 'humidity':
        w = get_weather_simple()
        print(f"{w['humidity']}")
    
    elif cmd == 'wind':
        w = get_weather_simple()
        print(f"{w['wind']}")
    
    elif cmd == 'aspects':
        a = get_astrological_aspects()
        print(f"☉ Sol in {a['sun']}")
        print(f"☽ Lua in {a['moon']}")
    
    elif cmd == 'aspect_details':
        a = get_astrological_aspects()
        for p1, asp, p2, desc in a['aspects']:
            print(f"{p1} {asp} {p2}")
    
    elif cmd == 'hour_now':
        h = get_current_planetary_hour()
        planet_pt = PLANETARY_NAMES_PT.get(h['planet'], h['planet'])
        print(f"{h['glyph']} {planet_pt}")
    
    elif cmd == 'hours_list':
        hours = get_planetary_hours()
        now_h = datetime.datetime.now().hour
        for i in range(now_h, min(now_h + 3, 24)):
            h = hours[i]
            marker = " (nunc)" if i == now_h else ""
            print(f"{i:02d}:00 {h['glyph']} {h['planet']}{marker}")
    
    elif cmd == 'ritual_do':
        r = get_ritual_recommendations()
        for ritual in r['do']:
            print(f"${{alignc}}>> {ritual}")
    
    elif cmd == 'ritual_avoid':
        r = get_ritual_recommendations()
        for avoid in r['avoid']:
            print(f"${{alignc}}XX Evite: {avoid}")
    
    elif cmd == 'moon_phase':
        m = calculate_lunar_phase()
        print(m['name'])
    
    elif cmd == 'moon_age':
        m = calculate_lunar_phase()
        print(f"{m['age']:.1f}d")
    
    elif cmd == 'moon_illum':
        m = calculate_lunar_phase()
        print(f"{m['illumination']:.0f}%")
    
    elif cmd == 'goetic_hour':
        h = get_current_planetary_hour()
        hour_data = RITUAL_CORRESPONDENCES['planetary_hour'].get(h['planet'], {})
        goetic = hour_data.get('goetic', 'N/A')
        print(goetic)
    
    elif cmd == 'all':
        print("=== TEMPORARIS GOETIA ===")
        print("\n[Calendário]")
        print(generate_calendar())
        print("\n[Clima]")
        w = get_weather_simple()
        print(f"{w['condition']}, {w['temp']}")
        print("\n[Aspectos]")
        a = get_astrological_aspects()
        print(f"Sol: {a['sun']}, Lua: {a['moon']}")
        print("\n[Hora Planetária]")
        h = get_current_planetary_hour()
        print(f"{h['glyph']} {h['planet']}")
    
    else:
        print(f"Comando desconhecido: {cmd}")

if __name__ == '__main__':
    main()
