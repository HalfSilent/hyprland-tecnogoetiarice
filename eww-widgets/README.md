# EWW Tecno-Goetia

Widgets ElKowar's Wacky Widgets para o setup Tecno-Goetia no Hyprland.
Interface arcana moderna com tema ocultista/techno-goético.

## 📁 Estrutura de Instalação

Os arquivos devem ser instalados em `~/.config/eww/`:

```
~/.config/eww/
├── eww.yuck              # Entry point
├── eww.scss              # Estilos base
├── launch-eww-goetia.sh  # Inicializador principal
├── switch-to-eww.sh      # Reinicializador
├── widgets/
│   ├── portais.scss      # Estilos compartilhados
│   ├── sigil.yuck        # Portal Sigil [top-left]
│   ├── lunarium.yuck     # Portal Lunarium [top-right]
│   ├── temporal.yuck     # Portal Temporal [top-right]
│   └── systema.yuck      # Portal Systema [bottom-right]
└── scripts/
    ├── net-speed.sh          # Monitor de rede
    ├── lunar-grimoire.py     # Dados lunares + render
    ├── temporal-grimoire.py  # Calendário + clima + horas
    ├── sigil-render.py       # Renderização do sigilo
    └── orbit-render.py       # Sistema solar
```

## 🚀 Instalação

1. **Copiar arquivos para ~/.config/eww/:**
```bash
# Criar diretórios
mkdir -p ~/.config/eww/widgets
mkdir -p ~/.config/eww/scripts

# Copiar arquivos (execute a partir do diretório eww-widgets)
cp eww.yuck eww.scss launch-eww-goetia.sh switch-to-eww.sh ~/.config/eww/
cp widgets/* ~/.config/eww/widgets/
cp scripts/*.py scripts/*.sh ~/.config/eww/scripts/

# Tornar executáveis
chmod +x ~/.config/eww/scripts/*.py
chmod +x ~/.config/eww/scripts/*.sh
chmod +x ~/.config/eww/*.sh
```

2. **Instalar dependências:**
```bash
# Pillow para renderização das imagens
sudo dnf install python3-pillow
# ou
pip3 install Pillow
```

3. **Iniciar:**
```bash
~/.config/eww/launch-eww-goetia.sh
```

## 📍 Portais

| Portal | Posição | Conteúdo |
|--------|---------|----------|
| sigil-portal | top-left | Sigilo goético + Rede + Disco |
| lunarium-portal | top-right | Fases lunares + Correspondências esotéricas |
| temporal-portal | top-right | Calendário + Clima + Hora planetária |
| systema-portal | bottom-right | Sistema Solar em tempo real |

## 🎮 Comandos

```bash
# Iniciar tudo
~/.config/eww/launch-eww-goetia.sh

# Reiniciar
~/.config/eww/switch-to-eww.sh

# Controle manual
cd ~/.config/eww
eww daemon
eww open sigil-portal
eww close sigil-portal
eww close-all
eww reload
eww kill

# Ver status
eww ping
eww active-windows
eww logs
```

## 🎨 Paleta

| Cor | Hex | Uso |
|-----|-----|-----|
| Fundo ritualístico | `#0a0508` | Background dos portais |
| Violeta arcana | `#9b59b6` | Bordas, títulos |
| Carmesim ritual | `#ff3333` | Destaques, alertas |
| Âmbar | `#ffcc00` | Textos importantes, títulos |
| Ciano místico | `#00ffff` | Temperatura, dados técnicos |
| Névoa | `#c2c0c2` | Texto secundário |

## 📜 Scripts Python

Os scripts em `scripts/` geram imagens em `/tmp/`:

- `/tmp/goetia_sigil_render.png` - Sigilo goético renderizado
- `/tmp/goetia_lunarium.png` - Imagem da fase lunar atual
- `/tmp/goetia_calendar.png` - Calendário mensal
- `/tmp/goetia_solar.png` - Sistema solar em tempo real

## ⚠️ Notas

- **Interface de rede:** O widget Sigil usa `wlp5s0` por padrão. Se sua interface for diferente, edite `widgets/sigil.yuck`.
- **Localização:** O widget Temporal usa Salvador, Bahia para dados de clima. Altere em `scripts/temporal-grimoire.py` se necessário.

⛧ Sicut superius, sic inferius ⛧
