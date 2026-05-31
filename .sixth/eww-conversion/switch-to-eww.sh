#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# ◆ SWITCH TO EWW — Transição de Conky para EWW ◆
# ═══════════════════════════════════════════════════════════════════════════

echo -e "\033[38;5;135m⛧\033[0m Iniciando transição Conky → EWW..."

# 1. Parar Conky
echo "◆ Banishando Conky..."
pkill -f conky 2>/dev/null
sleep 1

# 2. Verificar se EWW está rodando, se não, iniciar
if ! /sbin/eww ping >/dev/null 2>&1; then
    echo "◆ Iniciando daemon EWW..."
    cd ~/.config/eww && /sbin/eww daemon &
    sleep 2
fi

# 3. Gerar imagens
echo "◆ Gerando sigilos..."
python3 ~/.config/conky/scripts/temporal-grimoire.py calendar_render >/dev/null 2>&1 &
python3 ~/.config/conky/scripts/lunar-grimoire.py render >/dev/null 2>&1 &
python3 ~/.config/conky/scripts/sigil-neo-merge.py >/dev/null 2>&1 &
python3 ~/.config/conky/scripts/orbit-render.py >/dev/null 2>&1 &
sleep 2

# 4. Abrir portais
echo "◆ Abrindo portais..."
/sbin/eww open sigil-portal 2>/dev/null
/sbin/eww open lunarium-portal 2>/dev/null
/sbin/eww open temporal-portal 2>/dev/null
/sbin/eww open systema-portal 2>/dev/null

echo -e "\033[38;5;214m✦\033[0m Transição completa!"
echo ""
echo "Portais ativos:"
/sbin/eww active-windows | sed 's/^/  ⛧ /'
