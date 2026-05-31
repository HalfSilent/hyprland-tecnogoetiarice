# ⛧ ILUSTRAÇÃO DO LAYOUT EWW — TECNO-GOETIA v6.0 ⛧

## 🖥️ Tela 1920×1080 (Monitor Principal)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  WAYBAR (44px) — Tema Goetia                                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌─────────────────────────────┐    ┌─────────────────┐  ┌───────────────┐ │
│  │                             │    │                 │  │               │ │
│  │    SIGIL PORTAL             │    │   TEMPORAL      │  │   LUNARIUM    │ │
│  │    (840 × 600)              │    │   (420 × 520)   │  │   (280 × 420) │ │
│  │                             │    │                 │  │               │ │
│  │  ┌─────────────────────┐    │    │  ◆◆◆           │  │  ◆◆◆         │ │
│  │  │  [Imagem Sigilo]    │    │    │  TEMPORARIS    │  │  LUNARIVM    │ │
│  │  │  440×550            │    │    │  GOETIA        │  │  GOETIA      │ │
│  │  │  Pentagrama +       │    │    │  ◆◆◆           │  │  ◆◆◆         │ │
│  │  │  Selo Salomônico    │    │    │                 │  │               │ │
│  │  └─────────────────────┘    │    │  [Calendário]   │  │  [Lua 140px]  │ │
│  │                             │    │  360×175 PNG    │  │               │ │
│  │  ◆ NET — RETIS ◆            │    │                 │  │  Fase: XXX    │ │
│  │  ↑ 1.2 MB/s  ↓ 45 MB/s      │    │  ◆ CLIMA ◆      │  │  12.3 dies    │ │
│  │                             │    │  Salvador, BA   │  │  87%          │ │
│  │  ◆ DISCI ET PARTITIO ◆      │    │  [Condição]     │  │               │ │
│  │  /      45G/100G            │    │  27°C (31°C)    │  │  ◆ ESPIRITVS ◆│ │
│  │  /home  120G/500G           │    │  💧78%  💨14km/h│  │  Astaroth     │ │
│  │  /dados 890G/2T             │    │                 │  │  Grande Duque │ │
│  │                             │    │  ◆ HORAE ◆      │  │  Sabedoria... │ │
│  │  [NOVO] TOP 5 PROCESSOS     │    │  ☽ Lua [hora]   │  │               │ │
│  │  NOM         CPU%  MEM% PID │    │  [hora vigente] │  │  ◆ DEIDADES ◆│ │
│  │  firefox     12%   3%   4231│    │                 │  │  Hécate, Selen│ │
│  │  hyprland    8%    2%   1122│    │  ⛧ Goetia:      │  │               │ │
│  │  python3     5%    1%   8877│    │  Paimon, Belial │  │  ◆ ELEMENTVM ◆│ │
│  │  eww         3%    1%   3344│    │                 │  │  Fogo/Luz     │ │
│  │  spotify     2%    4%   5566│    │  [NOVO]         │  │  Metal: Ouro  │ │
│  │                             │    │  ◆ RITVALES ◆   │  │               │ │
│  │  GPU: 45%  VRAM: 2G/8G      │    │  >> Invocação   │  │  ◆ CRYSTALLI ◆│ │
│  │                             │    │  XX Evite: Fogo │  │  Pedra da Lua │ │
│  │                             │    │                 │  │               │ │
│  └─────────────────────────────┘    └─────────────────┘  └───────────────┘ │
│                                                                             │
│  ┌─────────────────────────────────────┐    ┌─────────────────────────────┐│
│  │                                     │    │                             ││
│  │   ZODIACVM PORTAL  [NOVO]           │    │   SYSTEMA SOLARE            ││
│  │   (840 × 280)                       │    │   (600 × 310)               ││
│  │                                     │    │                             ││
│  │  ◆ ZODIACVM · PLANETAE ◆           │    │  ◆ SYSTEMA SOLARE ◆        ││
│  │                                     │    │                             ││
│  │  ☉ Sol    in Leo  15°              │    │  [Imagem Sistema Solar]     ││
│  │  ☽ Lua    in Virgo  8°             │    │  600×310 PNG                ││
│  │  ☿ Mercúrio in Cancer 22°          │    │                             ││
│  │  ♀ Vênus  in Leo  3°               │    │  Sol em Leo · 15.4°         ││
│  │  ♂ Marte  in Aries  28°            │    │  Planetas em tempo real     ││
│  │  ♃ Júpiter in Taurus 12°           │    │  Roda zodiacal + órbitas    ││
│  │  ♄ Saturno in Pisces  5°           │    │                             ││
│  │  ♅ Urano  in Taurus  25°           │    │  ◆                          ││
│  │  ♆ Netuno in Aries   2°            │    │                             ││
│  │                                     │    │                             ││
│  └─────────────────────────────────────┘    └─────────────────────────────┘│
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## 🎨 Detalhes dos Portais

### SIGIL PORTAL (top-left) — v5.3
**Dimensões:** 840 × 600  
**Novidades em relação ao Conky:**
- ✅ Mantém imagem do sigilo renderizado (440×550)
- ✅ Mantém NET (↑↓ speeds + totais)
- ✅ Mantém DISCO (/ /home /dados)
- ⭐ **NOVO:** Top 5 processos por CPU/MEM com PID
- ⭐ **NOVO:** GPU usage + VRAM via `/sys/class/drm/card1/device/`
- ⭐ **NOVO:** Barras de progresso CSS para CPU/RAM (alternativa aos graphs)

### TEMPORAL PORTAL (top-right) — v2.5
**Dimensões:** 420 × 520  
**Posição:** `x=320 da direita` (à esquerda do Lunarium)  
**Correções em relação ao EWW atual:**
- ✅ Corrige sobreposição com Lunarium (antes ambos em x=16)
- ⭐ **NOVO:** Seção ◆ RITVALE RECOMMENDATVM ◆
  - `>>` Rituais recomendados (clima + lua + hora)
  - `XX` Rituais a evitar
- ⭐ **NOVO:** Data por extenso em latim ("Dies Lunae · 10 Aprilis · 2026")

### LUNARIUM PORTAL (top-right) — v1.1
**Dimensões:** 280 × 420  
**Posição:** `x=16 da direita` (canto direito)  
**Status:** Completo, sem alterações necessárias

### SYSTEMA SOLARE (bottom-right) — v2.0
**Dimensões:** 600 × 310  
**Novidades:**
- ⭐ **NOVO:** Header ◆ SYSTEMA SOLARE ◆ com borda dourada
- ⭐ **NOVO:** Footer decorativo ◆
- ⭐ **NOVO:** Info "Sol em [Signo] · [Graus]°" abaixo da imagem

### ZODIACVM PORTAL (bottom-left / middle-left) — v1.0 [NOVO]
**Dimensões:** 840 × 280  
**Posição:** `anchor="left bottom"` ou `anchor="left center"`  
**Conteúdo:**
- Conversão direta do `goetia-zodiac.conf`
- Planetas com símbolos ♄♃♂☉♀☿☽ + signos + graus
- Atualização a cada 1 hora via `planets.py` ou `astro_core.py`

## ⚠️ Limites & Decisões de Design

| Feature do Conky | Solução no EWW | Nota |
|-----------------|----------------|------|
| `cpugraph` 24px | SVG dinâmico gerado por Python a cada 2s | Complexo mas viável |
| `membar` 6px | CSS `scale` animation ou `revealer` | Mais leve que SVG |
| `upspeedgraph` 14px | SVG dinâmico com duas linhas (up/down) | Viable |
| `${top}` / `${top_mem}` | Script `ps` com cache de 2s | Leve |
| `${goto}` absoluto | Boxes aninhadas (`box :orientation "horizontal"`) | Layout flex |
| `${hr 1}` | `box` com `min-height: 1px` + cor | Simples |
| `own_window_argb_value=180` | CSS `background-color: rgba(...)` | Nativo EWW |

## 🗑️ O que vai para o Umbral (conky_old_backup)

Configs que **não serão convertidos** (funcionalidade já coberta ou obsoleta):
- `goetia.conf` — CPU/RAM genérico (coberto pelo Sigil + Waybar)
- `goetia-topleft.conf` — Versão antiga do Sigil
- `goetia-left.conf` — Painel unificado (muito grande, funcionalidade duplicada)
- `goetia-bottomleft.conf` — Nexus Terrae (coberto pelo Sigil + Zodiac)
- `goetia-sys.conf` — Sys compacto (coberto pelo Sigil)
- `goetia-sys-solare.conf` — Versão antiga do Systema
- `goetia-luna.conf` — Lua simples (Lunarium é superior)
- `goetia-positions.conf` — Doc de posições (obsoleto no EWW)

---

## 🚀 Próximos Passos (aguardando sua aprovação)

1. **Corrigir** posição do Temporal (sobreposição com Lunarium)
2. **Completar** Temporal com Rituais + Data latina
3. **Completar** Systema com Header/Footer + Info solar
4. **Criar** script `top-processes.sh` (CPU/MEM/GPU)
5. **Criar** script `cpu-graph-svg.py` (SVG dinâmico)
6. **Criar** script `net-graph-svg.py` (SVG dinâmico)
7. **Criar** widget `zodiac.yuck` + incluir no `eww.yuck`
8. **Atualizar** `sigil.yuck` com top processos + GPU
9. **Mover** configs obsoletos para `conky_old_backup/`
