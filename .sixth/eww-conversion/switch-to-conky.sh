#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# ◆ SWITCH TO CONKY — Transição de EWW para Conky ◆
# ═══════════════════════════════════════════════════════════════════════════

echo -e "\033[38;5;135m⛧\033[0m Iniciando transição EWW → Conky..."

# 1. Fechar todos os portais EWW
echo "◆ Fechando portais EWW..."
/sbin/eww close-all 2>/dev/null
/sbin/eww kill 2>/dev/null
sleep 1

# 2. Iniciar Conky
echo "◆ Invocando Conky..."
~/.config/conky/launch-goetia.sh

echo -e "\033[38;5;214m✦\033[0m Transição completa!"
