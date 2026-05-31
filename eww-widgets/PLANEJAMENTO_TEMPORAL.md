# ⏳ TEMPORAL WIDGET — Plano de Implementação

## 📍 Posicionamento

```
┌─────────────────────────────────────────────────────────────┐
│  WAYBAR (44px)                                              │
│  ┌─────────────────────────┐  ┌─────────────────────────┐   │
│  │    [ESPAÇO LIVRE]       │  │   TEMPORAL WIDGET       │   │
│  │                         │  │   (top-right)           │   │
│  │                         │  │                         │   │
│  │                         │  └─────────────────────────┘   │
│  │                         │                               │
│  │    [OUTROS WIDGETS]     │  ┌─────────────────────────┐   │
│  │                         │  │   SYSTEMA SOLARE        │   │
│  │                         │  │   (bottom-right)        │   │
│  │                         │  │                         │   │
│  └─────────────────────────┘  └─────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

### Coordenadas Calculadas:

| Valor | Cálculo | Resultado |
|-------|---------|-----------|
| **x** | 1920 - largura_widget | `x = 1296px` (colado na direita) |
| **y** | 44 (waybar) + 10px | `y = 54px` (10px abaixo do waybar) |
| **largura** | definido | 420px |
| **altura** | definido | 520px |

---

## 📊 Conteúdo do Widget

### Seção 1: Header
```
◆◆◆
TEMPORARIS
GOETIA
◆◆◆
```

### Seção 2: Data por Extenso
```
Dies Lunae · 10 Aprilis · 2026
```

### Seção 3: Calendário
- Imagem PNG: `/tmp/goetia_calendar.png` (gerada por temporal-grimoire.py)
- Visual: Calendário mensal estilizado com dia atual destacado

### Seção 4: Clima (Salvador, Bahia)
```
◆ CLIMA ET CAELVM ◆
Salvador, Bahia
[Condição atual] [Temperatura]
💧 [Umidade]  💨 [Vento]
```

### Seção 5: Horas Planetárias
```
◆ HORAE PLANETARIAE ◆
[Hora atual planeta]
[hora vigente]
⛧ Goetia: [Espírito da hora]
```

---

## 🎨 Paleta de Cores (Tecno-Goetia)

| Elemento | Cor | Uso |
|----------|-----|-----|
| Fundo | `#0a0508` | Background do widget |
| Borda | `#cc66ff` | Roxo diferente do Systema (que é âmbar) |
| Título | `#ffcc00` | Âmbar/dourado |
| Textos | `#c2c0c2` | Névoa/prata |
| Destaques | `#00ffff` | Ciano (hora atual, clima) |
| Alertas | `#ff3333` | Carmesim (evitar ritual) |

---

## 📁 Estrutura de Arquivos

```
eww-widgets/
├── widgets/
│   ├── temporal.yuck          # Definição do widget
│   ├── systema.yuck
│   └── ...
├── scripts/
│   └── temporal-grimoire.py   # Script Python nativo
└── PLANEJAMENTO_TEMPORAL.md   # este arquivo
```

---

## ⚙️ Implementação Técnica

### Polls necessários:
```lisp
(defpoll weather :interval "600s" "python3 ~/GoetiaTec/eww-widgets/scripts/temporal-grimoire.py weather")
(defpoll temp :interval "600s" "python3 ~/GoetiaTec/eww-widgets/scripts/temporal-grimoire.py temp")
(defpoll humidity :interval "600s" "... humidity")
(defpoll wind :interval "600s" "... wind")
(defpoll hour_now :interval "60s" "... hour_now")
(defpoll goetic_hour :interval "300s" "... goetic_hour")
(defpoll data_extenso :interval "60s" "... data_extenso")
```

### Layout:
- Box vertical com espaçamento controlado
- Imagem do calendário no meio
- Seções de texto acima e abaixo
- Borda roxa `#cc66ff` para diferenciar do Systema (âmbar)

---

## ✅ Checklist de Implementação

- [x] Criar `temporal.yuck`
- [x] Criar script `temporal-grimoire.py`
- [x] Atualizar `eww.yuck` (include)
- [x] Configurar posição: x=1296, y=54
- [x] Testar polls
- [x] Renderização de calendário

---

## 🎯 Status

> Widget implementado e funcional no **top-right**, a **10px do waybar**, **colado na borda direita**, mostrando data por extenso, calendário, clima e hora planetária.
