#!/bin/bash
IFACE="wlp5s0"
CACHE="/tmp/eww-net-${IFACE}.cache"
INTERVAL=2

RX_NOW=$(cat /sys/class/net/${IFACE}/statistics/rx_bytes 2>/dev/null || echo 0)
TX_NOW=$(cat /sys/class/net/${IFACE}/statistics/tx_bytes 2>/dev/null || echo 0)

fmt() {
  local bytes=$1
  if command -v numfmt >/dev/null 2>&1; then
    numfmt --to=iec-i --suffix=B --padding=7 "$bytes" 2>/dev/null | tr -d ' '
  else
    awk -v b="$bytes" 'BEGIN{split("B KiB MiB GiB TiB",u); n=1; while(b>=1024&&n<5){b/=1024;n++} printf "%.1f%s",b,u[n]}'
  fi
}

if [ -f "$CACHE" ]; then
  read -r RX_OLD TX_OLD < "$CACHE"
  RX_DIFF=$((RX_NOW - RX_OLD)); [ "$RX_DIFF" -lt 0 ] && RX_DIFF=0
  TX_DIFF=$((TX_NOW - TX_OLD)); [ "$TX_DIFF" -lt 0 ] && TX_DIFF=0
  DOWN_SPEED=$(fmt $((RX_DIFF / INTERVAL)))
  UP_SPEED=$(fmt $((TX_DIFF / INTERVAL)))
else
  DOWN_SPEED="0 B"; UP_SPEED="0 B"
fi

echo "$RX_NOW $TX_NOW" > "$CACHE"

printf '{"up_speed":"%s","down_speed":"%s","up_total":"%s","down_total":"%s"}\n' \
  "$UP_SPEED" "$DOWN_SPEED" "$(fmt "$TX_NOW")" "$(fmt "$RX_NOW")"
