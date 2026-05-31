#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# ◆ LAUNCH EWW GOETIA — Inicializador dos Portais Arcanos ◆
# ═══════════════════════════════════════════════════════════════════════════

EWW_DIR="$HOME/.config/eww"
EWW_BIN="/sbin/eww"

# Cores para output
VIOLET='\033[38;5;135m'
AMBER='\033[38;5;214m'
RESET='\033[0m'

log_arcane() {
    echo -e "${VIOLET}⛧${RESET} $1"
}

log_ritual() {
    echo -e "${AMBER}◆${RESET} $1"
}

# Verificar se eww está instalado
if [ ! -x "$EWW_BIN" ]; then
    log_arcane "ERRO: EWW não encontrado em $EWW_BIN"
    exit 1
fi

cd "$EWW_DIR" || exit 1

# Encerrar instâncias anteriores
log_arcane "Banishando portais antigos..."
$EWW_BIN kill 2>/dev/null
sleep 1

# Gerar imagens necessárias
log_ritual "Invocando sigilos..."
python3 ~/.config/conky/scripts/temporal-grimoire.py calendar_render >/dev/null 2>&1 &
python3 ~/.config/conky/scripts/lunar-grimoire.py render >/dev/null 2>&1 &
python3 ~/.config/conky/scripts/sigil-neo-merge.py >/dev/null 2>&1 &
python3 ~/.config/conky/scripts/orbit-render.py >/dev/null 2>&1 &

# Aguardar geração das imagens
sleep 2

# Iniciar daemon
log_arcane "Abrindo círculo de invocação..."
$EWW_BIN daemon &
sleep 2

# Abrir portais
log_ritual "Manifestando portais..."

# Portal Sigil (top-left)
$EWW_BIN open sigil-portal 2>/dev/null && log_arcane "✦ Sigil Portal: ATIVO" || log_arcane "✦ Sigil Portal: FALHA"

# Portal Lunarium (top-right)
$EWW_BIN open lunarium-portal 2>/dev/null && log_arcane "☽ Lunarium Portal: ATIVO" || log_arcane "☽ Lunarium Portal: FALHA"

# Portal Temporal (top-right, deslocado)
$EWW_BIN open temporal-portal 2>/dev/null && log_arcane "◇ Temporal Portal: ATIVO" || log_arcane "◇ Temporal Portal: FALHA"

# Portal Systema (bottom-right)
$EWW_BIN open systema-portal 2>/dev/null && log_arcane "☉ Systema Portal: ATIVO" || log_arcane "☉ Systema Portal: FALHA"

log_arcane "⛧ Portais Goéticos manifestados ⛧"
echo ""
echo "Comandos úteis:"
echo "  eww close <portal>    - Fechar portal específico"
echo "  eww close-all         - Fechar todos os portais"
echo "  eww reload            - Recarregar configurações"
echo "  eww kill              - Encerrar daemon"
