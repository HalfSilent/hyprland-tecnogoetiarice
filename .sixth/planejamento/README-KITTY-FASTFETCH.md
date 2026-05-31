# 📜 DOCUMENTAÇÃO: Kitty + Fastfetch Arcanos

> **Criado em:** 2026-04-09 | **Status:** Pronto para aplicação

---

## 🗂️ Arquivos Criados

```
.sixth/planejamento/
├── kitty-tecnogoetia.conf          # Config completa do Kitty
├── fastfetch-config.jsonc          # Config do Fastfetch
├── fastfetch-ascii/                # ASCII arts alternativos
│   ├── elder-sign.txt              # ⛧ Símbolo de proteção
│   ├── cthulhu.txt                 # 🦑 Cabeça de Cthulhu
│   ├── necronomicon.txt            # 📕 Livro proibido
│   └── tentacles.txt               # 🐙 Tentáculos
└── README-KITTY-FASTFETCH.md       # Este arquivo
```

---

## 🐱 KITTY - "Miskatonic Terminal"

### Decisões de Design

#### Cores
| Elemento | Cor | Por quê? |
|----------|-----|----------|
| **Background** | `#0a0508` | Mesmo fundo do seu Hyprland (continuidade) |
| **Foreground** | `#c2c0c2` | Névoa prateada - legível mas etérea |
| **Cursor** | `#ffcc00` | Âmbar piscando = vela ritualística |
| **Selection** | `#9b59b6` | Violeta arcana (seleção = magia) |

#### Paleta ANSI Mapeada
```
Preto:   #1a0a15 / #3d2a35    (fundos sutis)
Vermelho: #ff3333 / #ff6666   (carmesim ritual)
Verde:    #2d4a3e / #4a8b2d   (pútrido de R'lyeh)
Amarelo:  #8b6914 / #ffcc00   (âmbar do grimório)
Azul:     #4a2d5c / #00ffff   (abismo/profundezas)
Magenta:  #9b59b6 / #cc66ff   (violeta arcana)
Ciano:    #4a7a8b / #66ccff   (névoa etérea)
Branco:   #8a8890 / #c2c0c2   (lua/perolado)
```

#### Características Especiais
- **Opacidade 95%** - Transparência sutil, não intrusiva
- **Padding 8x6** - Respiro ritualístico nas bordas
- **Tab bar estilo powerline** - Sincronizado com seu tema Waybar
- **Cursor block piscando** - Estilo retro/terminal antigo
- **Fonte VictorMono** - Já usada no sistema (consistência)

### Preview Visual (simulado)

```
┌──────────────────────────────────────────────────────┐
│ 📜 kitty-tecnogoetia.conf                            │ ⛧ 1
├──────────────────────────────────────────────────────┤
│ ⛧ igoraraujo@templo-goetia:~                         │
│ $ nvim kitty-tecnogoetia.conf                        │
│                                                      │
│ # ═══════════════════════════════════════════════   │
│ # ◆ KITTY - Terminal Arcano Miskatonic ◆            │
│ # ═══════════════════════════════════════════════   │
│                                                      │
│ # Cores ANSI - Mapeadas para a paleta Goética       │
│ color1  #ff3333  # Carmesim ritual                  │
│ color2  #2d4a3e  # Pútrido de R'lyeh                │
│                                                      │
│ ~                                                    │
│ ~                                                    │
│ ~                                                    │
│ ─ NORMAL ─                                    1,12  │
└──────────────────────────────────────────────────────┘
       ⛧ ⛧ ⛧ ⛧ (tab bar âmbar com roxo)
```

---

## 🎭 FASTFETCH - "Vislumbre do Vazio"

### Estrutura do Display

```
           ⛧
          /|\
         / | \
        /  |  \         ⛧ INVOCATOR
       /   ⛧   \        igoraraujo@templo-goetia
      /____|____\       ─────────────────────────
      \    |    /       📜 OS        ⛧ Nobara Linux (41)
       \   |   /        ⚙️  Kernel   ⛧ 6.12.15-200
        \  |  /         ⏳ Vigília   ⛧ 3 dias, 7 horas
         \ | /          🐚 Shell     ⛧ bash 5.2.32
          \|/           🌌 Dimensão  ⛧ Hyprland (Wayland)
           ⛧           🕯️  Terminal  ⛧ kitty
   ╔═══════════════╗   🎨 Tema      ⛧ Nobara
   ║  ELDER SIGN   ║   🗃️  Ícones    ⛧ oxygen
   ║  PROTECTION   ║   👆 Cursor     ⛧ TecnoGoetia
   ╚═══════════════╝   ─────────────────────────
                        🧠 CPU        ☾ Ryzen 9 5900X
                        🎮 GPU        ☾ RTX 3070
                        ☾ Memória    ☾ 12GB / 32GB
                        💾 Grimório   ☾ 200GB / 1TB
                        🔮 Essência   ☾ 85%
                        ─────────────────────────
                        🖥️  Vislumbre  🌍 1920x1080
                        🌍 Língua      🌍 pt_BR.UTF-8
                        
                        ⚠️  AVISO
                            O uso prolongado pode causar MADNESS
                        ⛧ Ph'nglui mglw'nafh Cthulhu R'lyeh... ⛧
```

### Cores Sincronizadas
- **Título (amarelo/âmbar):** Nome de usuário e host
- **Chaves (magenta):** OS, Kernel, CPU, etc
- **Separador (vermelho):** ⛧ entre key e value
- **Valores (branco):** Informações em si

### ASCII Arts Disponíveis

| Arquivo | Visual | Vibe |
|---------|--------|------|
| `elder-sign.txt` | ⛧ Estrela de 5 pontas | Proteção, misticismo |
| `cthulhu.txt` | 🦑 Cabeça com tentáculos | Horror cósmico |
| `necronomicon.txt` | 📕 Livro fechado | Grimório, conhecimento |
| `tentacles.txt` | 🐙 Tentáculos subindo | Abissal, orgânico |

**Padrão:** `cthulhu.txt` (mais icônico)

---

## 🔧 COMO APLICAR

### 1. Backup (sempre!)
```bash
# Kitty
cp ~/.config/kitty/kitty.conf ~/.config/kitty/kitty.conf.backup.$(date +%Y%m%d)

# Fastfetch
mkdir -p ~/.config/fastfetch/backup
cp ~/.config/fastfetch/config.jsonc ~/.config/fastfetch/backup/ 2>/dev/null || true
```

### 2. Aplicar Kitty
```bash
# Copiar config
cp kitty-tecnogoetia.conf ~/.config/kitty/kitty.conf

# Ou mesclar (se quiser manter configs pessoais)
cat kitty-tecnogoetia.conf >> ~/.config/kitty/kitty.conf
```

### 3. Aplicar Fastfetch
```bash
# Criar diretórios
mkdir -p ~/.config/fastfetch/ascii

# Copiar config
cp fastfetch-config.jsonc ~/.config/fastfetch/config.jsonc

# Copiar ASCII arts
cp fastfetch-ascii/*.txt ~/.config/fastfetch/ascii/

# Escolher qual usar (editar config.jsonc):
# "source": "~/.config/fastfetch/ascii/cthulhu.txt"
```

### 4. Testar
```bash
# Abrir novo Kitty
kitty

# Rodar fastfetch no novo terminal
fastfetch
```

---

## 🎨 CUSTOMIZAÇÕES POSSÍVEIS

### Mudar ASCII art do Fastfetch
Edite `~/.config/fastfetch/config.jsonc`:
```json
"logo": {
    "type": "file",
    "source": "~/.config/fastfetch/ascii/elder-sign.txt",  // ← Trocar aqui
    ...
}
```

### Adicionar mais cores ao Kitty
Adicione no `kitty.conf`:
```conf
# 256 colors extra (opcional)
color16 #8b6914   # Dourado enferrujado
color17 #4a1a1a   # Sangue seco
```

### Mudar citação do Fastfetch
No `config.jsonc`, procure por:
```json
{
    "type": "custom",
    "format": "\\e[35m│\\e[33m  \"The most merciful thing...\"  \\e[35m│\\e[0m"
}
```

**Outras citações sugeridas:**
- `"That is not dead which can eternal lie..."`
- `"We live on a placid island of ignorance..."`
- `"The oldest and strongest emotion... is fear"`

---

## 🐛 TROUBLESHOOTING

### Kitty ficou escuro demais?
```conf
# Aumentar opacity
background_opacity 0.98  # Ou 1.0 para opaco
```

### Fonte VictorMono não encontrada?
```conf
# Fallback para JetBrains Mono
font_family JetBrainsMono Nerd Font
```

### Fastfetch não mostra o ASCII?
```bash
# Verificar se arquivo existe
ls ~/.config/fastfetch/ascii/cthulhu.txt

# Ou usar tipo builtin
"logo": {
    "type": "builtin",
    "source": "arch"  // ou fedora, etc
}
```

---

## 📊 COMPARATIVO: Antes vs Depois

| Aspecto | Antes (Padrão) | Depois (Arcano) |
|---------|----------------|-----------------|
| **Fundo** | Preto puro `#000000` | Ritualístico `#0a0508` |
| **Cursor** | Bloco sólido branco | Âmbar piscando 🔥 |
| **Tabs** | Estilo simples | Powerline violeta/âmbar |
| **Opacidade** | 100% | 95% (sutil) |
| **Fastfetch** | Logo distribuição | Cthulhu/Elder Sign |
| **Info display** | Padrão | Com ⛧ separadores |

---

## ✨ EASTER EGGS

### No Kitty:
- Digite `ph'nglui` no terminal... (só uma sugestão de alias 😈)

### No Fastfetch:
- A última linha tem a citação em R'lyehian
- O aviso "MADNESS" muda de cor (vermelho piscante)

---

**⛧ Pronto para aplicação! ⛧**

Quer que eu aplique no sistema agora?
