# 🦑 PLANO DE EVOLUÇÃO: TECNO-GOETIA + LOVECRAFT

> **Status:** Planejamento | **Base:** Setup existente do usuário | **Data:** 2026-04-09

---

## 📊 DIAGNÓSTICO DO SETUP ATUAL

### O que já existe (e está FODA):

| Componente | Status Atual | Avaliação |
|------------|--------------|-----------|
| **Hyprland** | Configurado com workspaces planetários (☉☽♂☿♃♀♄) | ⭐⭐⭐⭐⭐ |
| **Waybar** | Estilo arcana com símbolos ⛧, glow effects | ⭐⭐⭐⭐⭐ |
| **Conky** | Widgets: temporal, lunarium, sigil, systema | ⭐⭐⭐⭐⭐ |
| **EWW** | Widget básico criado, imagens Astaroth | ⭐⭐⭐ |
| **Dunst** | Tema arcano configurado | ⭐⭐⭐⭐ |
| **Wallpapers** | eyes-spike.png, morte-gravura.jpg | ⭐⭐⭐⭐ |
| **Kitty** | Configuração padrão (regrediu do tema) | ⭐⭐ |
| **Fuzzel** | Não verificado tema custom | ⭐⭐ |
| **Fastfetch** | Não verificado | ⭐ |

### Cores Atuais (Tecno-Goetia):
```
#0a0508 - Fundo (quase preto ritualístico)
#9b59b6 - Violeta arcana
#ff3333 - Carmesim/vermelho ritual
#ffcc00 - Âmbar/dourado
#00ffff - Ciano/místico
#c2c0c2 - Névoa/prata
```

---

## 🎯 PROPOSTAS DE EVOLUÇÃO

### 1. KITTY - Terminal Arcano Lovecraftiano

**Problema:** Config atual é padrão (monospace, sem tema)

**Proposta:** Tema "Miskatonic Terminal"

```
Características:
├── Background: #0a0508 (fundo ritualístico escuro)
├── Foreground: #c2c0c2 (névoa/prata)
├── Cursor: #ffcc00 piscando (estilo vela ritualística)
├── Seleção: #9b59b6 com alpha
├── Cores ANSI adaptadas da paleta Tecno-Goetia
├── Fonte: VictorMono Nerd Font + tamanho 12
├── Opacity: 0.95 (transparência sutil)
├── Background_image: opcional - sigilo sutil
└── Shell_integration: enabled

Bônus - Mensagens de MOTD:
    "Ph'nglui mglw'nafh Cthulhu R'lyeh wgah'nagl fhtagn"
    "That is not dead which can eternal lie..."
    "The oldest and strongest emotion..."
```

---

### 2. FUZZEL - Menu Grimório

**Problema:** Tema padrão do fuzzel

**Proposta:** Tema "Grimório de Invocação"

```
Características:
├── Background: #0a0508 com 95% opacity
├── Texto: #c2c0c2
├── Seleção: #9b59b6 com glow
├── Borda: #ffcc00 (âmbar) 2px
├── Border_radius: 8px
├── Fonte: VictorMono Nerd Font 11
├── Prompt: "⛧ Invocare: "
├── Icons: enabled
├── Anchors: center (aparece no centro tipo ritual)
└── Width: 50% da tela

Efeitos visuais:
    - Glow suave na borda
    - Sombra etérea (#9b59b6 com baixa opacidade)
```

---

### 3. FASTFETCH - Saudação Arcana

**Problema:** Não verificado/configurado

**Proposta:** Config "Vislumbre do Vazio"

```
Opções de ASCII Art:
├── Opção A: Cthulhu silhouette
├── Opção B: Necronomicon book
├── Opção C: Elder Sign (estrela de 5 pontas)
├── Opção D: Tentáculos
└── Opção E: Sigilo personalizado

Cores Fastfetch:
├── Logo: #ffcc00 (âmbar)
├── Título: #9b59b6 (violeta)
├── Info: #c2c0c2 (névoa)
├── Keys: #00ffff (ciano)
└── Separator: #ff3333 (carmesim)

Informações a mostrar:
    ⛧ OS: Nobara Linux (ocultista digital)
    ⛧ Kernel: versão
    ⛧ Shell: bash (zsh ritualístico?)
    ⛧ WM: Hyprland (Dimensão Wayland)
    ⛧ Terminal: Kitty (Olho de Miskatonic)
    ⛧ Uptime: tempo de vigília
    ⛧ Citação aleatória Lovecraft
```

---

### 4. EWW WIDGETS - Expansão Goética

**Problema:** Widget básico criado, subutilizado

**Proposta:** Widgets Lovecraftianos

```
Widget 1: "O Relógio de Azathoth"
├── Posição: top-center (acima do waybar)
├── Conteúdo: Hora atual com estilo cronômetro antigo
├── Visual: Fundo translúcido, números âmbar
└── Bônus: Data juliana ou "Dias desde o Despertar"

Widget 2: "Citações do Necronomicon"
├── Posição: bottom-right
├── Conteúdo: Citações aleatórias de Lovecraft
├── Mudança: A cada 5 minutos ou clique
├── Visual: Pergaminho estilizado
└── Exemplos:
    "The most merciful thing in the world..."
    "We live on a placid island of ignorance..."
    "That is not dead which can eternal lie..."

Widget 3: "Elder Sign Protector"
├── Posição: bottom-left
├── Visual: Elder Sign (simbolo de proteção)
├── Interatividade: Clique para "proteção" (screensaver?)
└── Glow: Pulsação suave em #00ffff

Widget 4: "Fases Lunares + Grimoire"
├── Posição: top-left (complementar ao conky)
├── Conteúdo: Fase lunar atual + ícone
├── Estilo: Mesma paleta do conky existente
└── Bônus: Dica de ritual baseado na fase
```

---

### 5. SCRIPTS DE AUTOMAÇÃO - Magia Digital

**Novos scripts propostos:**

```
Script: invocare.sh (launcher temático)
├── Função: Lançar apps com nome arcana
├── Sinônimos:
│   summon → sudo
│   banish → kill/pkill
│   scry → cat/less
│   transmute → convert/mv
│   unveil → ls/ll
│   etherealize → chmod +x
│   bind → ln -s
│   seal → chmod -x
└── Uso: invocare firefox → "Invocando o Navegador..."

Script: grimorio-quote.sh
├── Função: Mostrar citação aleatória Lovecraft
├── Saída: Formato para dunst ou terminal
├── Fonte: Array de 50+ citações
└── Uso: Binding no hyprland (Super+Shift+Q)

Script: star-alignment.sh
├── Função: Mostrar posição planetária atual
├── Saída: Planeta regente do dia + hora
├── Integração: Com conky existente
└── Bônus: "Conselho do dia" baseado na posição

Script: madness-level.sh
├── Função: Brincadeira - nível de insanidade do sistema
├── Baseado em: Uso de RAM/CPU/tempo awake
├── Saída: Barra de "sanidade" (100% = sano, 0% = MADNESS)
└── Uso: Widget ou notificação ocasional

Script: rlyeh-countdown.sh
├── Função: Contagem para algum evento estilizado
├── Base: "Quando Cthulhu acordar"
└── Saída: Dias restantes
```

---

### 6. WALLPAPERS - Biblioteca de R'lyeh

**Propostas de novos wallpapers (a criar/baixar):**

```
Categoria: Lovecraft Direto
├── Cthulhu emergindo do oceano (silhueta)
├── Biblioteca de Miskatonic (interior)
├── A rua de Innsmouth (vista portuária)
├── O observador na montanha
├── Dunwich Horror (silhueta na colina)
└── A cor que caiu do céu

Categoria: Ocultismo Real + Síntese
├── Sigillum Dei Aemeth (selo de John Dee)
├── Círculo de invocação Goética
├── Árvore da Vida (Kabbalah) estilizada
├── Ouroboros em neon
├── Selo dos 72 demônios (estilizado)
└── Pergaminho antigo com fórmulas

Categoria: Abstracto Cósmico
├── Nebulosa em tons de violeta/âmbar
├── Buraco negro / Singularidade
├── Geometria não-euclidiana
├── Tentáculos abstratos
├── Olho cósmico (referência ao Olho de Providence)
└── Portal dimensional

Categoria: Pixel Art / Retro
├── Cthulhu pixel art
├── Terminal retrô com temática
├── Grimório pixelado
└── ANSI art lovecraftiano
```

**Diretório sugerido:**
```
~/.config/wallpapers/
├── lovecraft/
│   ├── cthulhu-01.jpg
│   ├── miskatonic-01.jpg
│   └── innsmouth-01.jpg
├── occult/
│   ├── sigil-01.jpg
│   ├── circle-01.jpg
│   └── tree-of-life-01.jpg
├── abstract/
│   └── cosmic-01.jpg
└── current/ (link para o ativo)
```

---

### 7. ALIASES E FUNÇÕES SHELL

**Arquivo proposto:** `~/.config/aliases-goetia.sh`

```bash
# Navegação Arcana
alias grimorio='cd ~/Documentos && ls'
alias cripta='cd ~/.config && ls'
void='cd /tmp'

# Sistema
alias summon='sudo'
alias banish='pkill -9'
alias unveil='ls -la'
alias scry='cat'
alias scrymore='less'
alias transmute='mv'
alias duplicate='cp'
alias etherealize='chmod +x'
alias seal='chmod -x'
alias bind='ln -s'
alias unbind='unlink'

# Informações
alias vislumbre='fastfetch'
alias augurio='curl wttr.in'
alias constellation='hostname -I'
alias void-whispers='dmesg | tail'

# Apps com nomes temáticos
alias necronomicon='man'
alias crystal-ball='htop'
alias astral-projection='ssh'
alias summon-firefox='firefox'
alias summon-kitty='kitty'

# Diversos
alias phnglui='echo "Ph ng\'lui mglw\'nafh Cthulhu R\'lyeh wgah\'nagl fhtagn"'
alias roll-madness='echo $((RANDOM % 100))"% de sanidade restante"'
```

---

### 8. NOTIFICAÇÕES DUNST - Aperfeiçoamentos

**Melhorias sugeridas:**

```
Categorias de ícones:
├── critical: Elder Sign vermelho
├── normal: ⛧ ou ☉
├── low: ✦ discreto
└── custom:
    - download: 📜 (pergaminho)
    - music: 🎵 (nota/canto)
    - battery: 🔮 (cristal)

Sons (se habilitado):
├── Normal: Sino de igreja distante (grave)
├── Critical: Riso gutural distorcido
└── Low: Sussurro/breeze

Ações:
├── Clique direito: Banish (fechar)
├── Clique esquerdo: Invoke (abrir/app)
└── Scroll: Ver histórico
```

---

### 9. HYPRLAND.EXTRAS - Bindings e Regras

**Novos bindings sugeridos:**

```
Super + Shift + Q → grimorio-quote.sh (citação aleatória)
Super + Shift + M → madness-level.sh (nível de insanidade)
Super + Alt + W → cycle-wallpaper.sh (próximo wallpaper)
Super + Grave → special workspace "void"
Super + Shift + Grave → movetoworkspace special:void
Super + B → toggle-waybar.sh (esconder/mostrar barra arcana)
Super + N → dunst-history.sh (histórico de notificações)
Super + F1 → help-goetia.sh (atalhos do sistema)
```

**Window rules novos:**
```
# Apps flutuantes com estilo
float + size para:
- calculadoras
- gerenciadores de senha
- pop-ups de notificação
- imagens pré-visualizadas

# Opacidade especial
opacity 0.9 para:
- terminais (já tem)
- editores de texto
- leitores de PDF

# Grimório (workspace especial)
special workspace "void":
- Terminal de logs
- Htop
- Journalctl
```

---

### 10. DOCUMENTAÇÃO - O Códice

**Criar arquivo:** `~/GoetiaTec/.sixth/CODEX_TECNO_GOETIA.md`

```
Conteúdo:
1. Significado dos símbolos usados
2. Origem dos 7 workspaces planetários
3. Referências Lovecraftianas no sistema
4. Referências de ocultismo real usadas
5. Como personalizar/adicionar novos rituais (scripts)
6. Troubleshooting arcano
```

---

## 📋 PRIORIDADES DE IMPLEMENTAÇÃO

### Fase 1: Fundação (Alta prioridade)
1. ☐ Kitty - tema arcana completo
2. ☐ Fastfetch - configuração inicial
3. ☐ Aliases shell - arquivo base

### Fase 2: Interface (Média prioridade)
4. ☐ Fuzzel - tema grimório
5. ☐ Dunst - refinamentos e ícones
6. ☐ Wallpapers - coletar/criar novos

### Fase 3: Expansão (Baixa prioridade)
7. ☐ EWW widgets adicionais
8. ☐ Scripts de automação
9. ☐ Documentação do Códice

---

## 🔮 REFERÊNCIAS DE OCULTISMO REAL (para pesquisa)

### Grimórios Históricos:
- **Chave de Salomão (Clavicula Salomonis)** - c. 14-15 século
- **Lemegeton (A Goécia menor)** - 72 demônios e seus selos
- **Liber Juratus Honorii (Sworn Book)** - ritual de visão beatífica
- **De Occulta Philosophia (Agrippa)** - 3 volumes, base da tradição

### Símbolos para incorporar:
- **Sigillum Dei Aemeth** - selo usado por John Dee
- **Enochian script** - "língua angelical"
- **Quadratura do círculo** - alquimia
- **Ouroboros** - eterno retorno
- **Tetragrammaton** - nome de 4 letras

### Lovecraftianos:
- **Elder Sign** - proteção contra o Grande Antigo
- **Yellow Sign** - do Rei de Amarelo
- **Sigil of the Gateway** - portal para outras dimensões
- **R'lyehian script** - linguagem de Cthulhu

---

## 🎨 PALETA EXPANDIDA (sugestões)

Além das cores atuais, adicionar:

```
Verde pútrido (R'lyeh):     #2d4a3e
Roxo profundo (vazio):      #1a0a2e
Azul abissal:               #0a1a3e
Dourado enferrujado:        #8b6914
Vermelho sangue seco:       #4a1a1a
Verde veneno:               #4a8b2d
```

---

## 📝 NOTAS DE IMPLEMENTAÇÃO

### Compatibilidade:
- Tudo deve funcionar com Hyprland + Wayland
- Manter compatibilidade com Kitty, Fuzzel, Dunst atuais
- Scripts em Bash (compatível com Nobara/Fedora)

### Performance:
- EWW: Usar polling razoável (não menos que 1s)
- Conky: Já está otimizado
- Wallpapers: Usar swww (já configurado)

### Extensibilidade:
- Todos os scripts devem ser facilmente editáveis
- Cores centralizadas (variáveis)
- Documentar cada script

---

## ✅ CRITÉRIOS DE ACEITAÇÃO

- [ ] Não quebrar configurações existentes
- [ ] Manter tema coeso (Tecno-Goetia)
- [ ] Documentar todas as mudanças
- [ ] Fácil de reverter (backups automáticos)
- [ ] Performance preservada
- [ ] Código limpo e comentado

---

**⛧ Sicut superius, sic inferius ⛧**
*Como acima, assim abaixo*
