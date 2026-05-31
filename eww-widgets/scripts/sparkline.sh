#!/bin/bash
# sparkline.sh — gera sparkline ASCII para CPU ou NET
# Uso: sparkline.sh cpu|net_up|net_down

TYPE=${1:-cpu}
CACHE_DIR="/tmp/eww-sparkline"
CACHE_FILE="$CACHE_DIR/$TYPE.dat"
MAX_POINTS=30
SPARK="▁▂▃▄▅▆▇█"

mkdir -p "$CACHE_DIR"

# Obter valor atual
if [ "$TYPE" = "cpu" ]; then
  VAL=$(top -bn1 | grep "Cpu(s)" | awk '{print $2}' | cut -d'%' -f1)
  [ -z "$VAL" ] && VAL=0
elif [ "$TYPE" = "net_up" ]; then
  IFACE="wlp5s0"
  TX=$(cat /sys/class/net/${IFACE}/statistics/tx_bytes 2>/dev/null || echo 0)
  CACHE_TX="$CACHE_DIR/${TYPE}_tx.dat"
  if [ -f "$CACHE_TX" ]; then
    OLD_TX=$(cat "$CACHE_TX")
    DIFF=$((TX - OLD_TX))
    [ "$DIFF" -lt 0 ] && DIFF=0
    VAL=$((DIFF / 1024))
  else
    VAL=0
  fi
  echo "$TX" > "$CACHE_TX"
else
  IFACE="wlp5s0"
  RX=$(cat /sys/class/net/${IFACE}/statistics/rx_bytes 2>/dev/null || echo 0)
  CACHE_RX="$CACHE_DIR/${TYPE}_rx.dat"
  if [ -f "$CACHE_RX" ]; then
    OLD_RX=$(cat "$CACHE_RX")
    DIFF=$((RX - OLD_RX))
    [ "$DIFF" -lt 0 ] && DIFF=0
    VAL=$((DIFF / 1024))
  else
    VAL=0
  fi
  echo "$RX" > "$CACHE_RX"
fi

# Atualizar histórico
if [ -f "$CACHE_FILE" ]; then
  HIST=$(cat "$CACHE_FILE")
else
  HIST=""
fi
HIST="$HIST $VAL"
HIST=$(echo "$HIST" | tr ' ' '\n' | tail -n "$MAX_POINTS" | tr '\n' ' ' | sed 's/^ *//;s/ *$//')
echo "$HIST" > "$CACHE_FILE"

# Gerar sparkline
MAX=$(echo "$HIST" | tr ' ' '\n' | sort -n | tail -1)
[ "$MAX" -eq 0 ] && MAX=1

RESULT=""
for v in $HIST; do
  idx=$((v * 8 / MAX))
  [ "$idx" -ge 8 ] && idx=7
  [ "$idx" -lt 0 ] && idx=0
  c=$(echo "$SPARK" | cut -c$((idx+1)))
  RESULT="${RESULT}${c}"
done

echo "$RESULT"
