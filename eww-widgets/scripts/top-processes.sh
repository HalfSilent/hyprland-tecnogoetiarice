#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# ◆ TOP PROCESSVS — Top 5 por CPU, MEM e GPU ◆
# ═══════════════════════════════════════════════════════════════════════════

MODE="${1:-cpu}"

if [ "$MODE" = "cpu" ]; then
    ps -eo pid,comm,pcpu,pmem --sort=-pcpu | head -n 6 | tail -n 5 | awk '{
        name=$2
        if (length(name) > 12) name=substr(name,1,12)
        printf "%-12s %4s  %4s  %6s\n", name, $3, $4, $1
    }'
elif [ "$MODE" = "mem" ]; then
    ps -eo pid,comm,pmem,pcpu --sort=-pmem | head -n 6 | tail -n 5 | awk '{
        name=$2
        if (length(name) > 12) name=substr(name,1,12)
        printf "%-12s %4s  %4s  %6s\n", name, $3, $4, $1
    }'
elif [ "$MODE" = "gpu" ]; then
    # Tentar ler AMD GPU
    GPU_BUSY=$(cat /sys/class/drm/card1/device/gpu_busy_percent 2>/dev/null || echo "N/A")
    VRAM_USED=$(cat /sys/class/drm/card1/device/mem_info_vram_used 2>/dev/null || echo 0)
    VRAM_TOTAL=$(cat /sys/class/drm/card1/device/mem_info_vram_total 2>/dev/null || echo 0)
    if [ "$VRAM_TOTAL" != "0" ] && [ "$VRAM_TOTAL" != "N/A" ]; then
        VRAM_USED_MB=$((VRAM_USED / 1048576))
        VRAM_TOTAL_MB=$((VRAM_TOTAL / 1048576))
        echo "GPU ${GPU_BUSY}%  VRAM ${VRAM_USED_MB}M/${VRAM_TOTAL_MB}M"
    else
        echo "GPU N/A  VRAM N/A"
    fi
else
    echo "Uso: $0 [cpu|mem|gpu]"
fi
