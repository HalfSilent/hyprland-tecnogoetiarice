#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# ◆ DATA LATINA — Dies Lunae · 10 Aprilis · 2026 ◆
# ═══════════════════════════════════════════════════════════════════════════

# Nomes dos dias em latim
DIES=(
    "Dies Lunae"      # Segunda
    "Dies Martis"     # Terça
    "Dies Mercurii"   # Quarta
    "Dies Iovis"      # Quinta
    "Dies Veneris"    # Sexta
    "Dies Saturni"    # Sábado
    "Dies Solis"      # Domingo
)

# Nomes dos meses em latim
MENSES=(
    "Ianuariis"   "Februariis"  "Martii"      "Aprilis"
    "Maii"        "Iunii"       "Iulii"       "Augusti"
    "Septembris"  "Octobris"    "Novembris"   "Decembris"
)

WD=$(date +%u)  # 1=Segunda...7=Domingo
DAY_IDX=$((WD - 1))
[ "$WD" -eq 7 ] && DAY_IDX=6

DIA_NOME="${DIES[$DAY_IDX]}"
DIA_NUM=$(date +%d | sed 's/^0//')
MES_IDX=$(date +%m | sed 's/^0//')
MES_NOME="${MENSES[$MES_IDX - 1]}"
ANO=$(date +%Y)

echo "${DIA_NOME} · ${DIA_NUM} ${MES_NOME} · ${ANO}"
