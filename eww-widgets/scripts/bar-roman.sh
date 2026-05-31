#!/bin/bash
# Gera uma barra estilo coluna romana com caracteres Unicode
# Uso: bar-roman.sh <percentual> <largura_em_caracteres>

PERC=$1
WIDTH=${2:-20}

FILLED=$((PERC * WIDTH / 100))
[ "$FILLED" -gt "$WIDTH" ] && FILLED=$WIDTH

EMPTY=$((WIDTH - FILLED))

# Caracteres que lembram colunas/segmentos romanos
BLOCK="▓"
EMPTY_CHAR="░"

printf "%${FILLED}s" | tr ' ' "$BLOCK"
printf "%${EMPTY}s" | tr ' ' "$EMPTY_CHAR"
