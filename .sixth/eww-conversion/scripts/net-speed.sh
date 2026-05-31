#!/bin/bash
# Script para calcular velocidade de rede em tempo real

IFACE="${1:-wlp5s0}"
CACHE_FILE="/tmp/eww_net_${IFACE}"

# Ler valores anteriores
if [ -f "$CACHE_FILE" ]; then
    read -r OLD_RX OLD_TX < "$CACHE_FILE"
else
    OLD_RX=0
    OLD_TX=0
fi

# Ler valores atuais
RX=$(cat /sys/class/net/$IFACE/statistics/rx_bytes 2>/dev/null || echo 0)
TX=$(cat /sys/class/net/$IFACE/statistics/tx_bytes 2>/dev/null || echo 0)

# Calcular diferença (velocidade em bytes)
RX_DIFF=$((RX - OLD_RX))
TX_DIFF=$((TX - OLD_TX))

# Converter para KB/s
RX_KB=$((RX_DIFF / 1024))
TX_KB=$((TX_DIFF / 1024))

# Salvar valores atuais
echo "$RX $TX" > "$CACHE_FILE"

# Output baseado no argumento
if [ "$2" = "down" ]; then
    echo "${RX_KB} KB/s"
elif [ "$2" = "up" ]; then
    echo "${TX_KB} KB/s"
else
    echo "↓${RX_KB} ↑${TX_KB}"
fi
