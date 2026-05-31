#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lunar-grimoire.py — Calculadora Lunar Esotérica (Tecno-Goetia)

Baseada em:
- Ars Goetia (Lesser Key of Solomon, 17th century)
- Clavicula Salomonis (Key of Solomon)
- Magick in Theory and Practice (Aleister Crowley)
- Traditional Witchcraft & Hermeticism
- Astrological correspondences

Author: TecnoGoetia Project
Version: 1.0.0
"""

import math
import sys
from datetime import datetime, timezone
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# Importar cálculos astronômicos precisos
try:
    from astro_core import get_lunar_data, get_planet_positions
except ImportError:
    # Fallback se astro_core não estiver disponível
    get_lunar_data = None
    get_planet_positions = None

# ═══════════════════════════════════════════════════════════════════════════════
# CONSTANTES ASTRONÔMICAS PRECISES (fallback)
# ═══════════════════════════════════════════════════════════════════════════════

# Período sinódico lunar (dias) — valor IAU 2015
SYNODIC_MONTH = 29.530588861

# Referência: Lua Nova de 2000-01-06 18:14 UTC (J2000.0 epoch)
REFERENCE_NEW_MOON = datetime(2000, 1, 6, 18, 14, tzinfo=timezone.utc)

# ═══════════════════════════════════════════════════════════════════════════════
# CORRESPONDÊNCIAS GOÉTICAS E OCULTAS
# ═══════════════════════════════════════════════════════════════════════════════

GOETIC_CORRESPONDENCES = {
    'new': {
        'demon': 'Agares',
        'rank': 'Dux #2',
        'power': 'Inícios, linguagem, estabilidade',
        'color': '#1a0a2e',
        'element': 'Água / Void',
        'metal': 'Chumbo',
        'direction': 'Norte',
    },
    'waxing_crescent': {
        'demon': 'Bune',
        'rank': 'Duque #26',
        'power': 'Riqueza, eloquência, sabedoria',
        'color': '#2d1b4e',
        'element': 'Água Crescente',
        'metal': 'Estanho',
        'direction': 'Nordeste',
    },
    'first_quarter': {
        'demon': 'Valefar',
        'rank': 'Duque #6',
        'power': 'Uniões, amizades, traições',
        'color': '#4a306d',
        'element': 'Ar / Água',
        'metal': 'Cobre',
        'direction': 'Leste',
    },
    'waxing_gibbous': {
        'demon': 'Amon',
        'rank': 'Marquês #7',
        'power': 'Adivinhação, reconciliações',
        'color': '#6b4c9a',
        'element': 'Fogo / Água',
        'metal': 'Latão',
        'direction': 'Sudeste',
    },
    'full': {
        'demon': 'Astaroth',
        'rank': 'Grande Duque #29',
        'power': 'Sabedoria oculta, ciências, passado',
        'color': '#8b6914',
        'element': 'Fogo / Luz',
        'metal': 'Ouro',
        'direction': 'Sul',
    },
    'waning_gibbous': {
        'demon': 'Asmoday',
        'rank': 'Rei #32',
        'power': 'Conhecimento, artes matemáticas',
        'color': '#5a3d7a',
        'element': 'Terra / Água',
        'metal': 'Prata',
        'direction': 'Sudoeste',
    },
    'last_quarter': {
        'demon': 'Belial',
        'rank': 'Rei #68',
        'power': 'Favor, amizades, senador',
        'color': '#3d2654',
        'element': 'Terra',
        'metal': 'Ferro',
        'direction': 'Oeste',
    },
    'waning_crescent': {
        'demon': 'Andromalius',
        'rank': 'Grande Conde #72',
        'power': 'Justiça, punição, recuperação',
        'color': '#2a1a3e',
        'element': 'Terra / Void',
        'metal': 'Mercúrio',
        'direction': 'Noroeste',
    },
}

# Deidades Lunares por Tradição
LUNAR_DEITIES = {
    'greek': {
        'new': ['Hécate', 'Nyx'],
        'waxing': ['Artemis', 'Diana'],
        'full': ['Selene', 'Luna'],
        'waning': ['Hécate (Crone)'],
    },
    'egyptian': {
        'new': ['Neith', 'Nut'],
        'waxing': ['Isis (jovem)'],
        'full': ['Isis', 'Astarte'],
        'waning': ['Nephthys', 'Serket'],
    },
    'mesopotamian': {
        'new': ['Ereshkigal'],
        'waxing': ['Inanna (descendo)'],
        'full': ['Sin', 'Nanna'],
        'waning': ['Inanna (ascendo)'],
    },
    'hindu': {
        'new': ['Kali', 'Chamunda'],
        'waxing': ['Parvati', 'Lakshmi'],
        'full': ['Lakshmi', 'Saraswati'],
        'waning': ['Kali (fúria)', 'Durga'],
    },
}

# Cristais e Pedras
CRYSTALS = {
    'new': ['Obsidiana', 'Ônix', 'Turmalina Negra', 'Jet'],
    'waxing': ['Quartzo Rosa', 'Água Marinha', 'Aventurina', 'Jade'],
    'full': ['Pedra da Lua', 'Cristal', 'Âmbar', 'Opala'],
    'waning': ['Labradorita', 'Ametista', 'Fluorita', 'Howlita'],
}

# Ervas e Incensos
HERBS = {
    'new': ['Mirra', 'Patchouli', 'Arruda', 'Mandrágora'],
    'waxing': ['Jasmim', 'Alecrim', 'Canela', 'Gengibre'],
    'full': ['Sândalo', 'Rosa', 'Lavanda', 'Camomila'],
    'waning': ['Eucalipto', 'Sálvia', 'Manjericão', 'Tomilho'],
}

# ═══════════════════════════════════════════════════════════════════════════════
# FUNÇÕES DE CÁLCULO ASTRONÔMICO
# ═══════════════════════════════════════════════════════════════════════════════

def calculate_lunar_phase():
    """
    Calcula a fase lunar atual com precisão astronômica.
    Usa Astropy/JPL quando disponível, fallback para cálculo aproximado.
    
    Returns:
        dict: Dicionário com dados da fase lunar
    """
    # Tentar usar cálculos precisos do astro_core
    if get_lunar_data is not None:
        try:
            data = get_lunar_data()
            phase_key = data['phase_key']
            category = phase_key.split('_')[0] if '_' in phase_key else phase_key
            
            # Mapear para categorias
            if category in ['waxing', 'first', 'waxing_gibbous']:
                category = 'waxing'
            elif category in ['waning', 'last', 'waning_gibbous']:
                category = 'waning'
            
            goetic = GOETIC_CORRESPONDENCES.get(phase_key, {})
            
            all_deities = []
            for tradition in LUNAR_DEITIES.values():
                all_deities.extend(tradition.get(category, []))
            
            return {
                'age_days': data['age_days'],
                'illumination': data['illumination'],
                'phase_name': data['phase_name'],
                'phase_key': phase_key,
                'category': category,
                'cycle_percent': data['cycle_percent'],
                'goetic': goetic,
                'deities': all_deities[:3],
                'crystals': CRYSTALS.get(category, []),
                'herbs': HERBS.get(category, []),
            }
        except Exception:
            pass  # Fallback para cálculo tradicional
    
    # Fallback: cálculo aproximado
    now = datetime.now(timezone.utc)
    diff = (now - REFERENCE_NEW_MOON).total_seconds()
    
    cycles = diff / (SYNODIC_MONTH * 86400)
    current_cycle = cycles % 1
    age_days = current_cycle * SYNODIC_MONTH
    illumination = (1 - math.cos(current_cycle * 2 * math.pi)) / 2 * 100
    
    if current_cycle < 0.01:
        phase_name = 'LUA NOVA'
        phase_key = 'new'
        category = 'new'
    elif current_cycle < 0.24:
        phase_name = 'CRESCENTE'
        phase_key = 'waxing_crescent'
        category = 'waxing'
    elif current_cycle < 0.26:
        phase_name = 'QUARTO CRESCENTE'
        phase_key = 'first_quarter'
        category = 'waxing'
    elif current_cycle < 0.49:
        phase_name = 'GIBOSA CRESCENTE'
        phase_key = 'waxing_gibbous'
        category = 'waxing'
    elif current_cycle < 0.51:
        phase_name = 'LUA CHEIA'
        phase_key = 'full'
        category = 'full'
    elif current_cycle < 0.74:
        phase_name = 'GIBOSA MINGUANTE'
        phase_key = 'waning_gibbous'
        category = 'waning'
    elif current_cycle < 0.76:
        phase_name = 'QUARTO MINGUANTE'
        phase_key = 'last_quarter'
        category = 'waning'
    else:
        phase_name = 'MINGUANTE'
        phase_key = 'waning_crescent'
        category = 'waning'
    
    goetic = GOETIC_CORRESPONDENCES.get(phase_key, {})
    
    all_deities = []
    for tradition in LUNAR_DEITIES.values():
        all_deities.extend(tradition.get(category, []))
    
    return {
        'age_days': age_days,
        'illumination': illumination,
        'phase_name': phase_name,
        'phase_key': phase_key,
        'category': category,
        'cycle_percent': current_cycle * 100,
        'goetic': goetic,
        'deities': all_deities[:3],
        'crystals': CRYSTALS.get(category, []),
        'herbs': HERBS.get(category, []),
    }

def get_next_phases(current_age, hours_ahead=168):
    """
    Calcula as próximas fases lunares importantes.
    
    Args:
        current_age: Idade atual da lua em dias
        hours_ahead: Horas para frente (default: 1 semana)
    
    Returns:
        list: Lista de próximas fases
    """
    remaining = SYNODIC_MONTH - current_age
    days_ahead = hours_ahead / 24
    
    phases = []
    
    # Próxima fase importante
    if current_age < 7.4:  # Antes do quarto crescente
        phases.append(('Quarto Crescente', 7.4 - current_age))
    if current_age < 14.8:  # Antes da cheia
        phases.append(('Lua Cheia', 14.8 - current_age))
    if current_age < 22.1:  # Antes do quarto minguante
        phases.append(('Quarto Minguante', 22.1 - current_age))
    
    # Próxima lua nova
    phases.append(('Lua Nova', remaining))
    
    return phases

# ═══════════════════════════════════════════════════════════════════════════════
# RENDERIZAÇÃO VISUAL
# ═══════════════════════════════════════════════════════════════════════════════

def render_lunar_disc(phase_data, output_path='/tmp/goetia_lunarium.png'):
    """
    Renderiza a lua com terminador exato para o widget.
    
    Args:
        phase_data: Dicionário da fase lunar
        output_path: Caminho para salvar PNG
    """
    # Dimensões
    IMG_W, IMG_H = 100, 100
    MOON_R = 45
    CX, CY = IMG_W // 2, IMG_H // 2
    
    # Cores tema Tecno-Goetia
    MOON_LIGHT = (221, 213, 199)    # Marfim
    MOON_DARK = (35, 25, 40)         # Violeta sombra
    MOON_EDGE = (123, 47, 255)       # Violeta elétrico
    
    # Criar imagem
    img = Image.new('RGBA', (IMG_W, IMG_H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Calcular terminador
    cycle = phase_data['cycle_percent'] / 100
    term_factor = -math.cos(2 * math.pi * cycle)
    half_w = MOON_R * abs(term_factor)
    
    # Desenhar disco escuro
    draw.ellipse([CX - MOON_R, CY - MOON_R, CX + MOON_R, CY + MOON_R],
                 fill=(*MOON_DARK, 255))
    
    # Desenhar iluminação
    for py in range(CY - MOON_R, CY + MOON_R + 1):
        for px in range(CX - MOON_R, CX + MOON_R + 1):
            dx = px - CX
            dy = py - CY
            if dx*dx + dy*dy > MOON_R*MOON_R:
                continue
            
            # Terminador elíptico
            if term_factor >= 0:
                lit = dx > (-half_w * math.sqrt(max(0, 1 - (dy/MOON_R)**2)))
            else:
                lit = dx < (half_w * math.sqrt(max(0, 1 - (dy/MOON_R)**2)))
            
            if lit:
                # Gradiente sutil
                dist_from_term = abs(dx - (-half_w if term_factor >= 0 else half_w) * 
                                    math.sqrt(max(0, 1 - (dy/MOON_R)**2)))
                blend = min(1.0, dist_from_term / (half_w * 0.3 + 1))
                blend = blend ** 0.6
                
                r = int(MOON_LIGHT[0] * blend)
                g = int(MOON_LIGHT[1] * blend)
                b = int(MOON_LIGHT[2] * blend)
                a = int(255 * blend)
                img.putpixel((px, py), (r, g, b, a))
    
    # Borda
    draw.ellipse([CX - MOON_R, CY - MOON_R, CX + MOON_R, CY + MOON_R],
                 outline=(*MOON_EDGE, 80), width=1)
    
    img.save(output_path)
    return output_path

# ═══════════════════════════════════════════════════════════════════════════════
# INTERFACE DE LINHA DE COMANDO
# ═══════════════════════════════════════════════════════════════════════════════

def main():
    """Função principal para CLI."""
    phase_data = calculate_lunar_phase()
    
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        
        if cmd == 'phase_name':
            print(phase_data['phase_name'])
        elif cmd == 'phase_key':
            print(phase_data['phase_key'])
        elif cmd == 'age':
            print(f"{phase_data['age_days']:.1f}")
        elif cmd == 'illum':
            print(f"{phase_data['illumination']:.0f}")
        elif cmd == 'cycle':
            print(f"{phase_data['cycle_percent']:.1f}")
        elif cmd == 'demon':
            print(phase_data['goetic'].get('demon', 'N/A'))
        elif cmd == 'rank':
            print(phase_data['goetic'].get('rank', 'N/A'))
        elif cmd == 'power':
            print(phase_data['goetic'].get('power', 'N/A'))
        elif cmd == 'element':
            print(phase_data['goetic'].get('element', 'N/A'))
        elif cmd == 'metal':
            print(phase_data['goetic'].get('metal', 'N/A'))
        elif cmd == 'direction':
            print(phase_data['goetic'].get('direction', 'N/A'))
        elif cmd == 'deities':
            print(', '.join(phase_data['deities']))
        elif cmd == 'crystals':
            print(', '.join(phase_data['crystals'][:2]))
        elif cmd == 'herbs':
            print(', '.join(phase_data['herbs'][:2]))
        elif cmd == 'all':
            print(f"Fase: {phase_data['phase_name']}")
            print(f"Idade: {phase_data['age_days']:.1f} dias")
            print(f"Iluminação: {phase_data['illumination']:.1f}%")
            print(f"Espírito: {phase_data['goetic'].get('demon', 'N/A')}")
            print(f"Deidades: {', '.join(phase_data['deities'])}")
        elif cmd == 'render':
            render_lunar_disc(phase_data)
        else:
            print(phase_data['phase_name'])
    else:
        print(phase_data['phase_name'])

if __name__ == '__main__':
    main()
