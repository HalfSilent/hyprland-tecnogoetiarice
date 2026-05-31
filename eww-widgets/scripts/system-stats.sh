#!/bin/bash
export LC_NUMERIC=C
# system-stats.sh — CPU, RAM, Temperaturas, Uptime, Load Average

# CPU %
CPU=$(top -bn1 | grep "Cpu(s)" | awk '{print $2}' | cut -d'%' -f1)
[ -z "$CPU" ] && CPU=0

# RAM
read -r MEM_TOTAL MEM_USED <<< "$(free -m | awk '/Mem:/ {print $2, $3}')"
MEM_PCT=$(awk -v u="$MEM_USED" -v t="$MEM_TOTAL" 'BEGIN{printf "%.0f", u*100/t}')

# Temperaturas
cpu_temp=$(cat /sys/class/hwmon/hwmon*/temp1_input 2>/dev/null | head -1 | awk '{printf "%.0f", $1/1000}')
[ -z "$cpu_temp" ] && cpu_temp=$(sensors 2>/dev/null | grep -i 'cpu\|tdie\|tctl' | head -1 | grep -oP '\d+\.?\d*' | head -1 | cut -d. -f1)
[ -z "$cpu_temp" ] && cpu_temp="—"

gpu_temp=$(cat /sys/class/drm/card1/device/hwmon/hwmon*/temp1_input 2>/dev/null | head -1 | awk '{printf "%.0f", $1/1000}')
[ -z "$gpu_temp" ] && gpu_temp="—"

nvme_temp=$(cat /sys/class/nvme/nvme*/device/hwmon/hwmon*/temp1_input 2>/dev/null | head -1 | awk '{printf "%.0f", $1/1000}')
[ -z "$nvme_temp" ] && nvme_temp="—"

# Uptime
uptime_sec=$(cat /proc/uptime | awk '{print $1}' | cut -d. -f1)
up_days=$((uptime_sec / 86400))
up_hours=$(((uptime_sec % 86400) / 3600))
up_mins=$(((uptime_sec % 3600) / 60))
if [ "$up_days" -gt 0 ]; then
  UPTIME="${up_days}d ${up_hours}h ${up_mins}m"
else
  UPTIME="${up_hours}h ${up_mins}m"
fi

# Load average
LOAD=$(cut -d' ' -f1-3 /proc/loadavg)

printf '{"cpu":%.1f,"mem_pct":%s,"mem_used":"%sM","mem_total":"%sM","cpu_temp":"%s","gpu_temp":"%s","nvme_temp":"%s","uptime":"%s","load":"%s"}\n' \
  "$CPU" "$MEM_PCT" "$MEM_USED" "$MEM_TOTAL" "$cpu_temp" "$gpu_temp" "$nvme_temp" "$UPTIME" "$LOAD"
