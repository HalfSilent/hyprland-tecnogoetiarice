#!/bin/bash
export LC_ALL=C.UTF-8

get_disk() { df -h "$1" 2>/dev/null | awk 'NR==2 {print $3,$2,$5}'; }

bar() {
  local perc=$1
  local width=${2:-15}
  local filled=$((perc * width / 100))
  [ "$filled" -gt "$width" ] && filled=$width
  local empty=$((width - filled))
  printf '%*s' "$filled" '' | tr ' ' '#'
  printf '%*s' "$empty" '' | tr ' ' '-'
}

read -r RU RS RP <<< "$(get_disk /)"
read -r HU HS HP <<< "$(get_disk /home)"
read -r DU DS DP <<< "$(get_disk /dados)"

TOTAL_USED=$(df -h --total / /home /dados 2>/dev/null | awk '/total/ {print $3}')
TOTAL_SIZE=$(df -h --total / /home /dados 2>/dev/null | awk '/total/ {print $2}')

RP=${RP%\%}; HP=${HP%\%}; DP=${DP%\%}

printf '{"root_used":"%s","root_size":"%s","root_perc":%s,"root_bar":"%s","home_used":"%s","home_size":"%s","home_perc":%s,"home_bar":"%s","dados_used":"%s","dados_size":"%s","dados_perc":%s,"dados_bar":"%s","total_used":"%s","total_size":"%s"}\n' \
  "$RU" "$RS" "$RP" "$(bar "$RP" 15)" \
  "$HU" "$HS" "$HP" "$(bar "$HP" 15)" \
  "$DU" "$DS" "$DP" "$(bar "$DP" 15)" \
  "$TOTAL_USED" "$TOTAL_SIZE"
