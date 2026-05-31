# EWW Tecno-Goetia

Widgets ElKowar's Wacky Widgets para o setup Tecno-Goetia.
Conversao dos widgets Conky para EWW com interface mais moderna.

## Estrutura

```
~/.config/eww/
├── eww.yuck              # Entry point
├── eww.scss              # Estilos base
├── launch-eww-goetia.sh  # Inicializacao
├── switch-to-eww.sh      # Transicao Conky -> EWW
├── switch-to-conky.sh    # Transicao EWW -> Conky
├── widgets/
│   ├── portais.scss      # Estilos
│   ├── sigil.yuck        # Portal Sigil [top-left]
│   ├── lunarium.yuck     # Portal Lunarium [top-right]
│   ├── temporal.yuck     # Portal Temporal [bottom-left]
│   └── systema.yuck      # Portal Systema [bottom-right]
└── scripts/
    └── net-speed.sh      # Auxiliar rede
```

## Portais

| Portal | Posicao | Conteudo |
|--------|---------|----------|
| sigil-portal | top-left | Sigilo + Rede + Disco |
| lunarium-portal | top-right | Fases lunares + Espirito |
| temporal-portal | bottom-left | Calendario + Clima + Horas |
| systema-portal | bottom-right | Systema Solare |

## Comandos

```bash
# Iniciar tudo
~/.config/eww/launch-eww-goetia.sh

# Transicoes
~/.config/eww/switch-to-eww.sh
~/.config/eww/switch-to-conky.sh

# Controle manual
cd ~/.config/eww
eww daemon
eww open sigil-portal
eww close sigil-portal
eww close-all
eww reload
eww kill
```

## Paleta

- 0a0508 - Fundo ritualistico
- 9b59b6 - Violeta arcana
- ff3333 - Carmesim ritual
- ffcc00 - Ambar
- 00ffff - Cian mistico
- c2c0c2 - Nevoa
