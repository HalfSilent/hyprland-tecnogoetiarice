#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sigil-neo-merge.py v5.0 — Sigilo Goetia (Pillow render) + Hardware info

Layout: [sigil PNG centralizado no pentagrama via ${image}]  ${goto 460}  [hw info text]

v5.0: Selo Salomônico Animado — mandala giratória com hexagrama,
      símbolos planetários e letras hebraicas (rotação lenta).
      Cache fastfetch para permitir refresh rápido (10s).
v4.2: Sigilo extraido das imagens nwbg (transparencia real) e
      centralizado EXATAMENTE no centro do pentagrama/circulo magico.
      Glow duplo (violeta largo + justo) + linhas carmesim solidas.
"""

import os, datetime, math, subprocess, re, textwrap, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

# ── Paths ─────────────────────────────────────────────────────────────────────
SIGIL_DIR_NWBG = os.path.expanduser("~/Imagens/sigil-nwbg")
SIGIL_DIR_WBG  = os.path.expanduser("~/Imagens/sigils")
RENDER_PATH    = "/tmp/goetia_sigil_render.png"

# ── Layout ────────────────────────────────────────────────────────────────────
CANVAS_W  = 200
CANVAS_H  = 260
GOTO_PX   = 460
NEO_W     = 55
FONT_TAG  = "${font VictorMono Nerd Font:size=8}"
ROWS      = 36

# ── Colors ────────────────────────────────────────────────────────────────────
CARMESIM    = (196, 84, 90)
VIOLETA     = (155, 89, 182)
VIOLETA_DIM = (158, 125, 158)
AMBAR       = (201, 138, 96)

# ── File name mapping ─────────────────────────────────────────────────────────
FILE_MAP = {"aloces": "alloces", "samdusias": "amdusias", "ose": "osé"}

# ── Hardware labels ───────────────────────────────────────────────────────────
HARDWARE_LABELS = frozenset({
    "OS", "Host", "CPU",
    "GPU", "GPU 1", "GPU 2", "GPU 3",
    "Memory",
    "Disk (/)", "Disk (/dados)", "Disk (/home)",
})

# ── Citacoes dos 72 Demonios ─────────────────────────────────────────────────
DEMON_QUOTES = {
    "baal":          "Ver sem ser visto e o primeiro grau do poder verdadeiro.",
    "agares":        "Quem domina a lingua do outro governa o seu pensamento.",
    "vassago":       "O oculto nao esta alem do horizonte - esta alem do medo de olhar.",
    "samigina":      "A morte e apenas o limiar onde o espirito aprende novos idiomas.",
    "marbas":        "Toda enfermidade e uma pergunta que o corpo faz ao espirito.",
    "valefor":       "O que chamam de crime, a necessidade chamou de sobrevivencia.",
    "amon":          "O futuro e o passado se tocam no unico ponto que existe: agora.",
    "barbatos":      "Os animais falam a linguagem que os humanos esqueceram: a verdade.",
    "paimon":        "O conhecimento sem reverencia e uma faca sem cabo - fere o portador.",
    "buer":          "A logica e a sombra da sabedoria - correta, mas fria.",
    "gusion":        "Toda dignidade nao conquistada e um peso, nao um titulo.",
    "sitri":         "O desejo e a linguagem do inconsciente disfarcada de livre-arbitrio.",
    "beleth":        "O amor que nao se escolhe duas vezes nao merece o nome.",
    "leraje":        "A ferida que nao sara ensina mais do que a vitoria sem custo.",
    "eligos":        "Conhecer o futuro de uma guerra e saber quando nao lutar.",
    "zepar":         "O amor forcado nao e amor - e posse disfarcada de devocao.",
    "botis":         "Reconciliar inimigos nao e apagar o passado - e escolher outro futuro.",
    "bathin":        "A natureza nao tem segredos - so tem alunos impacientes.",
    "sallos":        "A paz obtida pela submissao nao e paz - e o silencio do derrotado.",
    "purson":        "O oculto nao fugiu - aguarda quem merece encontra-lo.",
    "marax":         "As estrelas nao ordenam o destino - ensinam quem sabe ler.",
    "ipos":          "A mente afiada e arma; a sabedoria decide quando usa-la.",
    "aim":           "O fogo nao discrimina - apenas revela o que resistia.",
    "naberius":      "A reputacao e um eco: o que voce grita define o que retorna.",
    "glasya-labolas":"O odio e o amor nascem da mesma fonte - a intensidade da atencao.",
    "bune":          "A eloquencia nao e dom das palavras certas - e silencio nos errados.",
    "ronove":        "Cada idioma e um universo: quem fala muitos habita muitos mundos.",
    "berith":        "A transmutacao comeca dentro - o ouro sobra apos a purificacao.",
    "astaroth":      "A historia nao e o passado - e a interpretacao do presente.",
    "forneus":       "A retorica faz a verdade soar convincente e a mentira razoavel.",
    "foras":         "A etica nao e codigo - e a resposta que voce da quando ninguem ve.",
    "asmoday":       "A matematica nao foi inventada - foi descoberta. Diferenca crucial.",
    "gaap":          "A filosofia questionou cada certeza que a humanidade ja teve.",
    "furfur":        "A tempestade nao e erro do tempo - e o tempo corrigindo o acumulo.",
    "marchosias":    "Lealdade sem discernimento nao e virtude - e servilismo nobre.",
    "stolas":        "As estrelas mostram que existe mais alem do que podemos alcancar.",
    "phenex":        "A poesia e a linguagem que a logica nunca conseguiu proibir.",
    "halphas":       "Fortalecer muralhas externas sem as internas e construir uma prisao.",
    "malphas":       "Conhecer o desejo do inimigo supera conhecer a sua forca.",
    "raum":          "O que foi destruido nao desapareceu - tornou-se espaco para o novo.",
    "focalor":       "O mar nao afoga - e a resistencia ao mergulho que mata.",
    "vepar":         "A profundidade do oceano e do inconsciente obedecem as mesmas leis.",
    "sabnock":       "A protecao verdadeira nao vem dos muros - vem do que voce defende.",
    "shax":          "O que nao podemos ver ou ouvir governa mais do que percebemos.",
    "vine":          "O que foi compreendido nao pode ser derrubado.",
    "bifrons":       "O lugar onde voce esta nao e quem voce e - so onde se encontra.",
    "uvall":         "O amor se reconhece como a lingua materna - sem precisar de ensino.",
    "haagenti":      "A sabedoria nao se acumula - destila-se das ilusoes descartadas.",
    "crocell":       "O oculto nao e perigoso - apenas protegido do olhar impuro.",
    "furcas":        "A logica sem intuicao e um mapa sem territorio.",
    "balam":         "Ser invisivel nao e nao existir - e existir alem da percepcao alheia.",
    "aloces":        "O cosmos nao explica o proposito - apenas revela a sua escala.",
    "camio":         "Os animais nao precisam de linguagem para a verdade - nos sim.",
    "murmur":        "A filosofia e o unico exercicio que fica mais forte com o tempo.",
    "orobas":        "A verdade nao precisa de aliados - persiste mesmo quando abandonada.",
    "gremory":       "O que amamos revela mais sobre nos do que o que odiamos.",
    "ose":           "A transformacao acontece naquilo que o homem decide ser.",
    "amy":           "A vaidade dos astros: brilham para ninguem em particular.",
    "oriax":         "Mudar de forma nao e trair a essencia - e demonstra-la.",
    "vapula":        "O oficio e a filosofia tornada gesto - cada movimento, uma decisao.",
    "zagan":         "O que nao muda pelo pensamento transmuta-se pela paciencia.",
    "valac":         "A serpente nao tentou Eva - deu-lhe o que ela ja desejava saber.",
    "andras":        "A discordia revela que nunca houve acordo real.",
    "haures":        "Conhecer o inimigo nao e odia-lo - e compreender o que o criou.",
    "andrealphus":   "A geometria e a linguagem que o universo usa para se descrever.",
    "cimejes":       "A gramatica nao constrange o pensamento - revela a sua estrutura.",
    "samdusias":     "A domesticacao e a arte de criar interdependencia com beneficio mutuo.",
    "belial":        "O favor concedido por medo nao e favor - e tributo.",
    "andromalius":   "A justica nao e vinganca - e restauracao do equilibrio perturbado.",
    "decarabia":     "Cada planta e uma farmacia - cabe ao sabio saber a dose.",
    "seere":         "A distancia e a resistencia que pomos entre nos e o que devemos ver.",
    "dantalion":     "Conhecer o pensamento alheio nao e controlar - e escolher responder.",
}

# ── Os 72 Demonios da Goetia ─────────────────────────────────────────────────
DEMONS = [
    ("baal","BAAL",1,"Rex","0-5 Aries"),("agares","AGARES",2,"Dux","5-10 Aries"),
    ("vassago","VASSAGO",3,"Princeps","10-15 Aries"),("samigina","SAMIGINA",4,"Marchio","15-20 Aries"),
    ("marbas","MARBAS",5,"Praeses","20-25 Aries"),("valefor","VALEFOR",6,"Dux","25-30 Aries"),
    ("amon","AMON",7,"Marchio","0-5 Taurus"),("barbatos","BARBATOS",8,"Dux","5-10 Taurus"),
    ("paimon","PAIMON",9,"Rex","10-15 Taurus"),("buer","BUER",10,"Praeses","15-20 Taurus"),
    ("gusion","GUSION",11,"Dux","20-25 Taurus"),("sitri","SITRI",12,"Princeps","25-30 Taurus"),
    ("beleth","BELETH",13,"Rex","0-5 Gemini"),("leraje","LERAJE",14,"Marchio","5-10 Gemini"),
    ("eligos","ELIGOS",15,"Dux","10-15 Gemini"),("zepar","ZEPAR",16,"Dux","15-20 Gemini"),
    ("botis","BOTIS",17,"Praeses","20-25 Gemini"),("bathin","BATHIN",18,"Dux","25-30 Gemini"),
    ("sallos","SALLOS",19,"Dux","0-5 Cancer"),("purson","PURSON",20,"Rex","5-10 Cancer"),
    ("marax","MARAX",21,"Comes","10-15 Cancer"),("ipos","IPOS",22,"Comes","15-20 Cancer"),
    ("aim","AIM",23,"Dux","20-25 Cancer"),("naberius","NABERIUS",24,"Marchio","25-30 Cancer"),
    ("glasya-labolas","GLASYA-LABOLAS",25,"Comes","0-5 Leo"),("bune","BUNE",26,"Dux","5-10 Leo"),
    ("ronove","RONOVE",27,"Marchio","10-15 Leo"),("berith","BERITH",28,"Dux","15-20 Leo"),
    ("astaroth","ASTAROTH",29,"Dux","20-25 Leo"),("forneus","FORNEUS",30,"Marchio","25-30 Leo"),
    ("foras","FORAS",31,"Praeses","0-5 Virgo"),("asmoday","ASMODAY",32,"Rex","5-10 Virgo"),
    ("gaap","GAAP",33,"Princeps","10-15 Virgo"),("furfur","FURFUR",34,"Comes","15-20 Virgo"),
    ("marchosias","MARCHOSIAS",35,"Marchio","20-25 Virgo"),("stolas","STOLAS",36,"Princeps","25-30 Virgo"),
    ("phenex","PHENEX",37,"Marchio","0-5 Libra"),("halphas","HALPHAS",38,"Comes","5-10 Libra"),
    ("malphas","MALPHAS",39,"Praeses","10-15 Libra"),("raum","RAUM",40,"Comes","15-20 Libra"),
    ("focalor","FOCALOR",41,"Dux","20-25 Libra"),("vepar","VEPAR",42,"Dux","25-30 Libra"),
    ("sabnock","SABNOCK",43,"Marchio","0-5 Scorpio"),("shax","SHAX",44,"Marchio","5-10 Scorpio"),
    ("vine","VINE",45,"Rex","10-15 Scorpio"),("bifrons","BIFRONS",46,"Comes","15-20 Scorpio"),
    ("uvall","UVALL",47,"Dux","20-25 Scorpio"),("haagenti","HAAGENTI",48,"Praeses","25-30 Scorpio"),
    ("crocell","CROCELL",49,"Dux","0-5 Sagittarius"),("furcas","FURCAS",50,"Eques","5-10 Sagittarius"),
    ("balam","BALAM",51,"Rex","10-15 Sagittarius"),("aloces","ALOCES",52,"Dux","15-20 Sagittarius"),
    ("camio","CAMIO",53,"Praeses","20-25 Sagittarius"),("murmur","MURMUR",54,"Dux","25-30 Sagittarius"),
    ("orobas","OROBAS",55,"Princeps","0-5 Capricorn"),("gremory","GREMORY",56,"Dux","5-10 Capricorn"),
    ("ose","OSE",57,"Praeses","10-15 Capricorn"),("amy","AMY",58,"Praeses","15-20 Capricorn"),
    ("oriax","ORIAX",59,"Marchio","20-25 Capricorn"),("vapula","VAPULA",60,"Dux","25-30 Capricorn"),
    ("zagan","ZAGAN",61,"Rex","0-5 Aquarius"),("valac","VALAC",62,"Praeses","5-10 Aquarius"),
    ("andras","ANDRAS",63,"Marchio","10-15 Aquarius"),("haures","HAURES",64,"Dux","15-20 Aquarius"),
    ("andrealphus","ANDREALPHUS",65,"Marchio","20-25 Aquarius"),("cimejes","CIMEJES",66,"Marchio","25-30 Aquarius"),
    ("samdusias","SAMDUSIAS",67,"Dux","0-5 Pisces"),("belial","BELIAL",68,"Rex","5-10 Pisces"),
    ("andromalius","ANDROMALIUS",69,"Comes","10-15 Pisces"),("decarabia","DECARABIA",70,"Marchio","15-20 Pisces"),
    ("seere","SEERE",71,"Princeps","20-25 Pisces"),("dantalion","DANTALION",72,"Dux","25-30 Pisces"),
]

# ── Longitude solar ───────────────────────────────────────────────────────────
def solar_longitude(dt):
    j2000 = datetime.datetime(2000, 1, 1, 12, 0)
    n = (dt - j2000).total_seconds() / 86400.0
    L = (280.460 + 0.9856474 * n) % 360
    g = math.radians((357.528 + 0.9856003 * n) % 360)
    return (L + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g)) % 360

# ── Helpers ───────────────────────────────────────────────────────────────────
def _find_sigil(name):
    """Localiza PNG: nwbg (transparente) primeiro, depois wbg."""
    mapped = FILE_MAP.get(name, name)
    for n in [name, mapped]:
        p = os.path.join(SIGIL_DIR_NWBG, n + "-removebg-preview.png")
        if os.path.exists(p):
            return p
        p = os.path.join(SIGIL_DIR_WBG, n + ".png")
        if os.path.exists(p):
            return p
    return None

def _load_font(size, bold=False):
    """Carrega VictorMono Nerd Font com fallback."""
    v = "Bold" if bold else "Regular"
    candidates = [
        f'/usr/share/fonts/nerd-fonts/VictorMono/VictorMonoNerdFont-{v}.ttf',
        f'/usr/share/fonts/victor-mono/VictorMono-{v}.ttf',
        f'/usr/share/fonts/TTF/VictorMono-{v}.ttf',
    ]
    for p in candidates:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()

def _extract_sigil_mask(src_path, target_size):
    """Extrai mascara L do sigilo.
    nwbg (alpha real) -> usa canal alpha.
    wbg (fundo branco) -> inverte luminancia.
    Retorna (mask, sw, sh)."""
    img = Image.open(src_path).convert('RGBA')
    r, g, b, a = img.split()
    alpha_arr = np.array(a)

    if alpha_arr.min() < 200:
        mask_arr = (alpha_arr > 30).astype(np.uint8) * 255
    else:
        gray = img.convert('L')
        gray_arr = np.array(gray)
        mask_arr = np.where(gray_arr < 140, 255, 0).astype(np.uint8)

    mask = Image.fromarray(mask_arr, 'L')
    w0, h0 = mask.size
    sc = min(target_size / w0, target_size / h0)
    sw, sh = int(w0 * sc), int(h0 * sc)
    mask = mask.resize((sw, sh), Image.LANCZOS)
    mask = mask.point(lambda p: 0 if p < 30 else min(255, int(p * 1.3)))
    return mask, sw, sh


# ==============================================================================
#  RENDER — sigilo centralizado no pentagrama
# ==============================================================================
def render_sigil(daemon, dname, rank, dnum, zodiac, demon_idx, quote):
    font_name  = _load_font(22, bold=True)
    font_rank  = _load_font(14, bold=True)
    font_quote = _load_font(11)

    img  = Image.new('RGBA', (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    glow = Image.new('RGBA', (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(glow)

    # ── Centro e raios ──
    cx = CANVAS_W // 2      # 220
    cy = 210                 # centro vertical do circulo
    R_outer  = 190
    R_inner  = R_outer - 12
    R_inner2 = R_inner - 4
    R_sigil  = int(R_inner2 * 0.90)

    # ── 1. Glow dos aneis ──
    for r, a in [(R_outer + 15, 20), (R_outer + 8, 35)]:
        gdraw.ellipse([cx - r, cy - r, cx + r, cy + r],
                      outline=(*VIOLETA, a), width=4)

    # ── 1b. SELO SALOMÔNICO ANIMADO ── rotação lenta (portal dimensional)
    _seal_rot = (time.time() / 120) * 360 % 360   # 1 volta a cada 2 min
    _seal_rot2 = -_seal_rot * 0.618                 # contra-rotação áurea

    # Fonte para glifos do selo
    try:
        _seal_font = ImageFont.truetype(
            '/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf', 13)
    except Exception:
        _seal_font = font_quote

    # Camada do selo (será rotacionada)
    seal_size = (R_outer + 10) * 2
    seal_img = Image.new('RGBA', (seal_size, seal_size), (0, 0, 0, 0))
    seal_draw = ImageDraw.Draw(seal_img)
    scx, scy = seal_size // 2, seal_size // 2
    sr = R_outer - 2

    # Hexagrama de Salomão (Estrela de Davi) — dois triângulos
    hex_r = int(sr * 0.55)
    for tri_offset, tri_alpha in [(0, 35), (180, 30)]:
        pts = []
        for k in range(3):
            a = math.radians(k * 120 + tri_offset - 90)
            pts.append((scx + hex_r * math.cos(a), scy + hex_r * math.sin(a)))
        for k in range(3):
            seal_draw.line([pts[k], pts[(k + 1) % 3]],
                           fill=(*CARMESIM, tri_alpha), width=1)

    # Símbolos planetários no anel externo
    PLANET_SYMS = '♄♃♂☉♀☿☽'
    sym_r = int(sr * 0.87)
    for k, sym in enumerate(PLANET_SYMS):
        a = math.radians(k * (360 / 7) - 90)
        sx = scx + sym_r * math.cos(a)
        sy = scy + sym_r * math.sin(a)
        seal_draw.text((sx, sy), sym, fill=(*VIOLETA, 55),
                       font=_seal_font, anchor='mm')

    # Letras hebraicas (nomes de poder) no anel médio
    HEBREW = 'אבגדהוזחטיכל'
    heb_r = int(sr * 0.72)
    for k, ch in enumerate(HEBREW):
        a = math.radians(k * 30 - 90)
        hx = scx + heb_r * math.cos(a)
        hy = scy + heb_r * math.sin(a)
        seal_draw.text((hx, hy), ch, fill=(*VIOLETA_DIM, 40),
                       font=_seal_font, anchor='mm')

    # Círculos decorativos internos
    for cr, ca in [(int(sr * 0.95), 25), (int(sr * 0.65), 18), (int(sr * 0.40), 12)]:
        seal_draw.ellipse([scx - cr, scy - cr, scx + cr, scy + cr],
                          outline=(*VIOLETA, ca), width=1)

    # Raios cruzados (8 raios sutis)
    for k in range(8):
        a = math.radians(k * 45)
        r1, r2 = int(sr * 0.42), int(sr * 0.62)
        seal_draw.line([
            (scx + r1 * math.cos(a), scy + r1 * math.sin(a)),
            (scx + r2 * math.cos(a), scy + r2 * math.sin(a))],
            fill=(*VIOLETA_DIM, 20), width=1)

    # Rotacionar e compor na glow layer
    seal_rot1 = seal_img.rotate(_seal_rot, resample=Image.BICUBIC,
                                expand=False, center=(scx, scy))
    # Posicionar no canvas
    paste_x = cx - scx
    paste_y = cy - scy
    gdraw_layer = Image.new('RGBA', (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    gdraw_layer.paste(seal_rot1, (paste_x, paste_y), seal_rot1)

    # Segundo selo (contra-rotação, mais interno e sutil)
    seal_inner = seal_img.resize((int(seal_size * 0.6), int(seal_size * 0.6)),
                                  Image.LANCZOS)
    si_cx, si_cy = seal_inner.size[0] // 2, seal_inner.size[1] // 2
    seal_rot2 = seal_inner.rotate(_seal_rot2, resample=Image.BICUBIC,
                                  expand=False, center=(si_cx, si_cy))
    px2 = cx - si_cx
    py2 = cy - si_cy
    gdraw_layer.paste(seal_rot2, (px2, py2), seal_rot2)

    # Merge selo na glow
    glow = Image.alpha_composite(glow, gdraw_layer)
    gdraw = ImageDraw.Draw(glow)   # re-attach draw

    # ── 2. Aneis solidos ──
    draw.ellipse([cx - R_outer, cy - R_outer, cx + R_outer, cy + R_outer],
                 outline=(*VIOLETA, 140), width=2)
    draw.ellipse([cx - R_inner, cy - R_inner, cx + R_inner, cy + R_inner],
                 outline=(*VIOLETA, 80), width=1)
    draw.ellipse([cx - R_inner2, cy - R_inner2, cx + R_inner2, cy + R_inner2],
                 outline=(*VIOLETA, 80), width=1)

    for frac in [0.75, 0.45, 0.25]:
        r = int(R_inner2 * frac)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r],
                     outline=(*VIOLETA_DIM, 15), width=1)

    # ── 3. Pentagramma (sutil) ──
    pent_r = R_inner2 - 6
    penta_pts = []
    for i in range(5):
        ang = math.radians(i * 72 - 90)
        penta_pts.append((cx + pent_r * math.cos(ang),
                          cy + pent_r * math.sin(ang)))
    for i in range(5):
        j = (i + 2) % 5
        draw.line([penta_pts[i], penta_pts[j]],
                  fill=(*VIOLETA_DIM, 30), width=1)
    for px, py in penta_pts:
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(*CARMESIM, 50))

    # ── 4. 72 marcas ──
    tick_offset = -demon_idx * 5
    for i in range(72):
        ang = math.radians(i * 5 + tick_offset - 90)
        if i == demon_idx:
            r1, r2 = R_outer + 1, R_outer + 10
            col, w = (*CARMESIM, 255), 2
            gdraw.line([(cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)),
                        (cx + (r2 + 4) * math.cos(ang), cy + (r2 + 4) * math.sin(ang))],
                       fill=(*CARMESIM, 90), width=5)
        elif i % 6 == 0:
            r1, r2 = R_outer + 1, R_outer + 7
            col, w = (*VIOLETA_DIM, 160), 1
        else:
            r1, r2 = R_outer + 1, R_outer + 4
            col, w = (*VIOLETA_DIM, 70), 1
        x1 = cx + r1 * math.cos(ang)
        y1 = cy + r1 * math.sin(ang)
        x2 = cx + r2 * math.cos(ang)
        y2 = cy + r2 * math.sin(ang)
        draw.line([(x1, y1), (x2, y2)], fill=col, width=w)

    # ── 5. Cruzes cardeais ──
    for deg in [0, 90, 180, 270]:
        ang = math.radians(deg - 90)
        draw.line([
            (cx + (R_inner2 - 2) * math.cos(ang), cy + (R_inner2 - 2) * math.sin(ang)),
            (cx + (R_inner + 2) * math.cos(ang),  cy + (R_inner + 2) * math.sin(ang))],
            fill=(*CARMESIM, 100), width=2)

    for i in range(12):
        ang = math.radians(i * 30 + 15 - 90)
        r = (R_inner + R_inner2) / 2
        x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
        draw.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(*VIOLETA, 110))

    # ══════════════════════════════════════════════════════════════════════
    #  6. SIGILO — centralizado no (cx, cy) do pentagrama
    # ══════════════════════════════════════════════════════════════════════
    src_path = _find_sigil(daemon)
    if src_path:
        sigil_diameter = int(R_sigil * 2)
        mask, sw, sh = _extract_sigil_mask(src_path, sigil_diameter)

        # Centralizar no centro exato do circulo
        ox = cx - sw // 2
        oy = cy - sh // 2

        # Glow largo (violeta, blur 12)
        gl_wide = Image.new('RGBA', (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
        gl_wide.paste(Image.new('RGBA', (sw, sh), (*VIOLETA, 160)),
                      (ox, oy), mask)
        gl_wide = gl_wide.filter(ImageFilter.GaussianBlur(12))

        # Glow justo (violeta forte, blur 5)
        gl_tight = Image.new('RGBA', (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
        gl_tight.paste(Image.new('RGBA', (sw, sh), (*VIOLETA, 220)),
                       (ox, oy), mask)
        gl_tight = gl_tight.filter(ImageFilter.GaussianBlur(5))

        # Linhas solidas (carmesim)
        sigil_layer = Image.new('RGBA', (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
        sigil_layer.paste(Image.new('RGBA', (sw, sh), (*CARMESIM, 255)),
                          (ox, oy), mask)
    else:
        gl_wide = gl_tight = sigil_layer = Image.new('RGBA', (CANVAS_W, CANVAS_H),
                                                      (0, 0, 0, 0))

    # ══════════════════════════════════════════════════════════════════════
    #  7. TEXTO — nome, rank, citacao abaixo do circulo
    # ══════════════════════════════════════════════════════════════════════
    ty = cy + R_outer + 25
    tx = CANVAS_W / 2

    draw.text((tx, ty), dname,
              fill=(*CARMESIM, 255), font=font_name, anchor="mt")
    gdraw.text((tx, ty), dname,
               fill=(*CARMESIM, 80), font=font_name, anchor="mt")
    bb = draw.textbbox((tx, ty), dname, font=font_name, anchor="mt")
    ty += bb[3] - bb[1] + 10

    rank_txt = rank + " #" + str(dnum) + "  |  " + zodiac
    draw.text((tx, ty), rank_txt,
              fill=(*AMBAR, 220), font=font_rank, anchor="mt")
    bb = draw.textbbox((tx, ty), rank_txt, font=font_rank, anchor="mt")
    ty += bb[3] - bb[1] + 10

    if quote:
        q_txt = '"' + quote + '"'
        wrapped = textwrap.fill(q_txt, width=50)
        for line in wrapped.split('\n'):
            draw.text((tx, ty), line,
                      fill=(*VIOLETA_DIM, 200), font=font_quote, anchor="mt")
            bb = draw.textbbox((tx, ty), line, font=font_quote, anchor="mt")
            ty += bb[3] - bb[1] + 5

    # ══════════════════════════════════════════════════════════════════════
    #  COMPOSICAO FINAL
    # ══════════════════════════════════════════════════════════════════════
    glow_blurred = glow.filter(ImageFilter.GaussianBlur(6))

    final = Image.new('RGBA', (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    final = Image.alpha_composite(final, glow_blurred)
    final = Image.alpha_composite(final, gl_wide)
    final = Image.alpha_composite(final, gl_tight)
    final = Image.alpha_composite(final, img)
    final = Image.alpha_composite(final, sigil_layer)

    final.save(RENDER_PATH)


# ==============================================================================
#  MAIN
# ==============================================================================
now = datetime.datetime.now()
demon_idx = int(solar_longitude(now) / 5) % 72
fname, dname, dnum, rank, zodiac = DEMONS[demon_idx]
quote = DEMON_QUOTES.get(fname, "")

render_sigil(fname, dname, rank, dnum, zodiac, demon_idx, quote)

# ── Hardware info via fastfetch (cache 60s para permitir refresh rápido do selo) ──
_HWCACHE = "/tmp/goetia_hw_cache.txt"
_HWCACHE_TTL = 60  # segundos

ansi_re = re.compile(r'\x1b\[[0-9;?]*[mGKHJA-Z]|\x1b\].*?(?:\x07|\x1b\\)')

def _fetch_hw():
    """Roda fastfetch; com cache para não sobrecarregar."""
    import json
    try:
        st = os.stat(_HWCACHE)
        if time.time() - st.st_mtime < _HWCACHE_TTL:
            with open(_HWCACHE) as f:
                return json.loads(f.read())
    except Exception:
        pass

    try:
        env = os.environ.copy()
        env["NO_COLOR"] = "1"
        lines = subprocess.run(
            ["fastfetch",
             "--structure", "OS:Host:CPU:GPU:Memory:Disk",
             "--logo", "none", "--config", "none"],
            capture_output=True, text=True, env=env, timeout=8
        ).stdout.splitlines()
    except Exception:
        lines = ["fastfetch error"]

    try:
        with open(_HWCACHE, 'w') as f:
            import json
            f.write(json.dumps(lines))
    except Exception:
        pass
    return lines

out = _fetch_hw()

def is_hw(line):
    s = line.strip()
    for lbl in HARDWARE_LABELS:
        if s.startswith(lbl + ":"):
            return True
    return False

hw_lines = [ansi_re.sub("", l)[:NEO_W] for l in out if is_hw(ansi_re.sub("", l))]

try:
    user = os.getenv("USER", "user")
    host = open("/etc/hostname").read().strip().split(".")[0]
except Exception:
    user, host = "user", "host"

sep_line = "-" * (len(user) + 1 + len(host))
hw_lines = [f"{user}@{host}", sep_line] + hw_lines

def fmt(line):
    if "@" in line and ":" not in line:
        u, _, h = line.partition("@")
        return f"${{color2}}{u}${{color5}}@${{color1}}{h}"
    if set(line.strip()) <= {"-"}:
        return f"${{color5}}{line}"
    m = re.match(r'^(\s*)([^:]+):\s*(.*)', line)
    if m:
        sp, lbl, val = m.groups()
        return f"{sp}${{color1}}{lbl}:${{color3}} {val}"
    return f"${{color3}}{line}"

hw_col = [fmt(l) for l in hw_lines]

hw_col += [
    "${color5}" + "-" * 32 + "${color}",
    "${color1}CPU  ${color3}${cpu}%  ${color7}${cpubar 6,195}${color}",
    "${color1}RAM  ${color3}${memperc}%  ${color7}${membar 6,195}${color}",
    "${color1}TEMP ${color4}${hwmon 0 temp 1}C${color}",
]

# ── Monitor de Processos (CPU, RAM, GPU, PID) ────────────────────────────────
hw_col += [
    "${color5}" + "-" * 32 + "${color}",
    "${color2}PROCESSVS${color5} ─ ${color1}CPU▾${color}",
    "${color5}NOM              CPU%  MEM%   PID${color}",
    "${color3}${top name 1}  ${top cpu 1}  ${top mem 1}  ${top pid 1}${color}",
    "${color3}${top name 2}  ${top cpu 2}  ${top mem 2}  ${top pid 2}${color}",
    "${color3}${top name 3}  ${top cpu 3}  ${top mem 3}  ${top pid 3}${color}",
    "${color3}${top name 4}  ${top cpu 4}  ${top mem 4}  ${top pid 4}${color}",
    "${color3}${top name 5}  ${top cpu 5}  ${top mem 5}  ${top pid 5}${color}",
    "${color5}" + "-" * 32 + "${color}",
    "${color2}MEMORIA${color5} ─ ${color1}MEM▾${color}",
    "${color5}NOM              MEM%  CPU%   PID${color}",
    "${color3}${top_mem name 1}  ${top_mem mem 1}  ${top_mem cpu 1}  ${top_mem pid 1}${color}",
    "${color3}${top_mem name 2}  ${top_mem mem 2}  ${top_mem cpu 2}  ${top_mem pid 2}${color}",
    "${color3}${top_mem name 3}  ${top_mem mem 3}  ${top_mem cpu 3}  ${top_mem pid 3}${color}",
    "${color5}" + "-" * 32 + "${color}",
    "${color2}GPU${color5} ─ ${color4}${execi 5 cat /sys/class/drm/card1/device/gpu_busy_percent 2>/dev/null || echo N/A}%${color}",
    "${color5}VRAM:${color3} ${execi 5 paste -d/ /sys/class/drm/card1/device/mem_info_vram_used /sys/class/drm/card1/device/mem_info_vram_total 2>/dev/null | awk -F/ '{printf \"%.0fM/%.0fM\", $1/1048576, $2/1048576}' || echo N/A}${color}",
]

# ==============================================================================
#  OUTPUT — coluna direita via ${goto}  (${image} tag fica no .conf)
# ==============================================================================
SEP = "${goto " + str(GOTO_PX) + "}"

max_lines = max(ROWS, len(hw_col))
for i in range(max_lines):
    right = hw_col[i] if i < len(hw_col) else ""
    print(FONT_TAG + SEP + right)
