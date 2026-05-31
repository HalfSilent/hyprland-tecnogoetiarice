#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# ◆ SWITCH TO EWW — Reinicializador dos Portais Arcanos ◆
# ═══════════════════════════════════════════════════════════════════════════

SCRIPT_DIR="$HOME/.config/eww/scripts"

echo -e "\033[38;5;135m⛧\033[0m Reiniciando EWW Goetia..."

# Verificar se scripts existem
if [ ! -d "$SCRIPT_DIR" ]; then
    echo "❌ ERRO: Diretório de scripts não encontrado: $SCRIPT_DIR"
    exit 1
fi

# 1. Fechar todos os portais EWW
echo "◆ Fechando portais..."
/sbin/eww close-all 2>/dev/null
/sbin/eww kill 2>/dev/null
sleep 1

# 2. Verificar se EWW está rodando, se não, iniciar
if ! /sbin/eww ping >/dev/null 2>&1; then
    echo "◆ Iniciando daemon EWW..."
    cd ~/.config/eww && /sbin/eww daemon &
    sleep 2
fi

# 3. Gerar imagens
echo "◆ Gerando sigilos..."
python3 "$SCRIPT_DIR/temporal-grimoire.py" calendar_render >/dev/null 2>&1 &
python3 "$SCRIPT_DIR/lunar-grimoire.py" render >/dev/null 2>&1 &
python3 "$SCRIPT_DIR/sigil-neo-merge.py" >/dev/null 2>&1 &
python3 "$SCRIPT_DIR/orbit-render.py" >/dev/null 2>&1 &
sleep 2

# 4. Abrir portais
echo "◆ Abrindo portais..."
/sbin/eww open sigil-portal 2>/dev/null
/sbin/eww open temporal-portal 2>/dev/null
/sbin/eww open lunarium-portal 2>/dev/null
/sbin/eww open systema-portal 2>/dev/null
/sbin/eww open zodiac-portal 2>/dev/null

echo -e "\033[38;5;214m✦\033[0m Reinicialização completa!"
echo ""
echo "Portais ativos:"
/sbin/eww active-windows | sed 's/^/  ⛧ /'
