#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════════════
# ◆ SIGIL RENDER — Renderização do Sigilo Goético para EWW ◆
# ═══════════════════════════════════════════════════════════════════════════

import math
import random

from PIL import Image, ImageDraw


def draw_arcane_circle(draw, center, radius, color, width=2):
    """Desenha um círculo arcana com marcas."""
    x, y = center
    draw.ellipse(
        [x - radius, y - radius, x + radius, y + radius], outline=color, width=width
    )

    # Adicionar marcas de grau
    for i in range(12):
        angle = math.radians(i * 30)
        inner_r = radius - 10
        outer_r = radius + 5
        x1 = x + inner_r * math.cos(angle)
        y1 = y + inner_r * math.sin(angle)
        x2 = x + outer_r * math.cos(angle)
        y2 = y + outer_r * math.sin(angle)
        draw.line([(x1, y1), (x2, y2)], fill=color, width=2)


def draw_pentagram(draw, center, radius, color, width=3):
    """Desenha um pentagrama."""
    x, y = center
    points = []

    # Pontos do pentagrama (começando do topo)
    for i in range(5):
        angle = math.radians(i * 72 - 90)
        px = x + radius * math.cos(angle)
        py = y + radius * math.sin(angle)
        points.append((px, py))

    # Desenhar linhas do pentagrama (1-3-5-2-4-1)
    draw.line([points[0], points[2]], fill=color, width=width)
    draw.line([points[2], points[4]], fill=color, width=width)
    draw.line([points[4], points[1]], fill=color, width=width)
    draw.line([points[1], points[3]], fill=color, width=width)
    draw.line([points[3], points[0]], fill=color, width=width)


def draw_heptagram(draw, center, radius, color, width=2):
    """Desenha um heptagrama (sete pontas)."""
    x, y = center
    points = []

    for i in range(7):
        angle = math.radians(i * 51.43 - 90)
        px = x + radius * math.cos(angle)
        py = y + radius * math.sin(angle)
        points.append((px, py))

    # Heptagrama {7/2} ou {7/3}
    for i in range(7):
        draw.line([points[i], points[(i + 2) % 7]], fill=color, width=width)


def draw_ouroboros(draw, center, radius, color):
    """Desenha um ouroboros estilizado."""
    x, y = center

    # Corpo serpentino simplificado como círculo irregular
    segments = 36
    points = []

    for i in range(segments):
        base_angle = math.radians(i * 10)
        # Variação sutil para efeito serpentino
        r_var = radius + math.sin(i * 0.5) * 5
        px = x + r_var * math.cos(base_angle)
        py = y + r_var * math.sin(base_angle)
        points.append((px, py))

    # Desenhar corpo
    for i in range(len(points) - 1):
        draw.line([points[i], points[i + 1]], fill=color, width=3)
    draw.line([points[-1], points[0]], fill=color, width=3)

    # Cabeça (triângulo apontando para cauda)
    head_angle = 0
    head_x = x + radius * math.cos(head_angle)
    head_y = y + radius * math.sin(head_angle)

    # Desenhar cabeça simples
    draw.polygon(
        [(head_x - 8, head_y - 8), (head_x + 8, head_y - 8), (head_x, head_y + 10)],
        fill=color,
    )


def draw_veves(draw, center, radius, color):
    """Desenha símbolos veve estilizados."""
    x, y = center

    # Cruz central com braços ondulados
    arm_length = radius * 0.4

    # Vertical
    draw.line([(x, y - arm_length), (x, y + arm_length)], fill=color, width=3)

    # Horizontal com curvas
    draw.line([(x - arm_length, y), (x + arm_length, y)], fill=color, width=3)

    # Pontas decorativas nos quatro pontos cardeais
    for angle in [0, 90, 180, 270]:
        rad = math.radians(angle)
        px = x + arm_length * math.cos(rad)
        py = y + arm_length * math.sin(rad)

        # Desenhar pequeno círculo nas pontas
        draw.ellipse([px - 6, py - 6, px + 6, py + 6], fill=color)
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(10, 5, 8))


def draw_sigil_base(draw, width, height):
    """Desenha o fundo e estrutura base do sigilo."""
    center = (width // 2, height // 2)

    # Cores
    violet = (155, 89, 182)
    crimson = (255, 51, 51)
    amber = (255, 204, 0)
    dark = (20, 10, 15)

    # Fundo com gradiente escuro
    for y in range(height):
        intensity = int(20 + (y / height) * 10)
        draw.line(
            [(0, y), (width, y)], fill=(intensity, intensity // 2, intensity // 1.5)
        )

    # Círculos concêntricos
    for r in [180, 160, 140, 120]:
        alpha = int(100 + (200 - r))
        color = (violet[0], violet[1], violet[2])
        draw_arcane_circle(draw, center, r, color, width=1)

    # Pentagrama central
    draw_pentagram(draw, center, 100, crimson, width=3)

    # Heptagrama externo
    draw_heptagram(draw, center, 135, amber, width=2)

    # Ouroboros externo
    draw_ouroboros(draw, center, 170, (192, 192, 194))

    # Veves internos
    draw_veves(draw, center, 60, violet)

    # Triângulos invertidos (simbolismo goético)
    triangle_points = []
    for i in range(3):
        angle = math.radians(i * 120 + 90)
        tx = center[0] + 80 * math.cos(angle)
        ty = center[1] + 80 * math.sin(angle)
        triangle_points.append((tx, ty))

    draw.polygon(triangle_points, outline=crimson, width=2)

    # Inverter triângulo interno
    inner_points = []
    for i in range(3):
        angle = math.radians(i * 120 - 90)
        tx = center[0] + 50 * math.cos(angle)
        ty = center[1] + 50 * math.sin(angle)
        inner_points.append((tx, ty))

    draw.polygon(inner_points, outline=amber, width=2)

    # Adicionar runas/símbolos nos círculos
    runes = ["ᚠ", "ᚢ", "ᚦ", "ᚨ", "ᚱ", "ᚲ", "ᚷ", "ᚹ"]
    for i, rune in enumerate(runes):
        angle = math.radians(i * 45)
        rx = center[0] + 150 * math.cos(angle)
        ry = center[1] + 150 * math.sin(angle)
        draw.text((rx - 8, ry - 8), rune, fill=amber)


def render_sigil():
    """Renderiza o sigilo completo em /tmp/goetia_sigil_render.png"""
    try:
        width, height = 880, 1100

        img = Image.new("RGB", (width, height), (10, 5, 8))
        draw = ImageDraw.Draw(img)

        # Desenhar estrutura base
        draw_sigil_base(draw, width, height)

        # Adicionar elementos de decodificação
        center = (width // 2, height // 2 - 50)

        # Círculo de invocação central
        draw.ellipse(
            [center[0] - 30, center[1] - 30, center[0] + 30, center[1] + 30],
            outline=(255, 51, 51),
            width=3,
        )

        # Triângulos de proteção
        for angle in [0, 120, 240]:
            rad = math.radians(angle)
            tx = center[0] + 115 * math.cos(rad)
            ty = center[1] + 115 * math.sin(rad)

            # Pequenos triângulos de proteção
            size = 15
            tri = [(tx, ty - size), (tx - size, ty + size), (tx + size, ty + size)]
            draw.polygon(tri, outline=(155, 89, 182), width=2)

        # Linhas de conexão entre elementos
        violet_light = (155, 89, 182, 100)
        for r in [100, 140]:
            for i in range(8):
                angle = math.radians(i * 45 + 22.5)
                x1 = center[0] + r * math.cos(angle)
                y1 = center[1] + r * math.sin(angle)
                x2 = center[0] + (r + 20) * math.cos(angle)
                y2 = center[1] + (r + 20) * math.sin(angle)
                draw.line([(x1, y1), (x2, y2)], fill=(100, 60, 120), width=1)

        img.save("/tmp/goetia_sigil_render.png")
        return True
    except Exception as e:
        print(f"Erro ao renderizar sigilo: {e}")
        return False


if __name__ == "__main__":
    success = render_sigil()
    print("OK" if success else "ERROR")
