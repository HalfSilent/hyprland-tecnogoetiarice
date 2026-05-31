#!/bin/bash
# hora-planetaria.sh — retorna a hora planetária atual

# Planetas na ordem de Chaldeus (do mais lento ao mais rápido)
PLANETS=("Saturno" "Júpiter" "Marte" "Sol" "Vênus" "Mercúrio" "Lua")
SYMBOLS=("♄" "♃" "♂" "☉" "♀" "☿" "☽")
ANGELS=("Cassiel" "Sachiel" "Samael" "Michael" "Anael" "Raphael" "Gabriel")

# Dia da semana (0=Domingo)
DOW=$(date +%w)
# Hora atual (0-23)
HOUR=$(date +%H)

# A primeira hora do dia é governada pelo planeta do dia
# Ordem dos planetas por dia: Sol, Lua, Marte, Mercúrio, Júpiter, Vênus, Saturno
FIRST_PLANET_BY_DAY=(3 6 2 5 1 4 0)  # Dom=Sol(3), Seg=Lua(6), Ter=Marte(2), Qua=Mercúrio(5), Qui=Júpiter(1), Sex=Vênus(4), Sab=Saturno(0)

FIRST=${FIRST_PLANET_BY_DAY[$DOW]}
PLANET_IDX=$(( (FIRST + HOUR) % 7 ))

echo "${SYMBOLS[$PLANET_IDX]} ${PLANETS[$PLANET_IDX]} — ${ANGELS[$PLANET_IDX]}"
