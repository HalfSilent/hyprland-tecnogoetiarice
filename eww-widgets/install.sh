#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# ◆ INSTALL EWW GOETIA — Instalador dos Portais Arcanos ◆
# ═══════════════════════════════════════════════════════════════════════════

set -e

SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="$HOME/.config/eww"

VIOLET='\033[38;5;135m'
AMBER='\033[38;5;214m'
GREEN='\033[38;5;82m'
RED='\033[38;5;196m'
RESET='\033[0m'

log() { echo -e "${VIOLET}⛧${RESET} $1"; }
success() { echo -e "${GREEN}✦${RESET} $1"; }
warn() { echo -e "${AMBER}◆${RESET} $1"; }
error() { echo -e "${RED}✗${RESET} $1"; }

echo -e "${VIOLET}"
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║         EWW TECNO-GOETIA — INSTALADOR ARCANO                 ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo -e "${RESET}"

# Verificar se está no diretório correto
if [ ! -f "$SOURCE_DIR/eww.yuck" ]; then
    error "Execute este script a partir do diretório eww-widgets/"
    exit 1
fi

log "Diretório fonte: $SOURCE_DIR"
log "Diretório destino: $TARGET_DIR"

# Criar estrutura de diretórios
log "Criando estrutura de diretórios..."
mkdir -p "$TARGET_DIR/widgets"
mkdir -p "$TARGET_DIR/scripts"

# Copiar arquivos principais
log "Copiando arquivos de configuração..."
cp -v "$SOURCE_DIR/eww.yuck" "$TARGET_DIR/"
cp -v "$SOURCE_DIR/eww.scss" "$TARGET_DIR/"

# Copiar scripts de inicialização
log "Copiando scripts de inicialização..."
cp -v "$SOURCE_DIR/launch-eww-goetia.sh" "$TARGET_DIR/"
cp -v "$SOURCE_DIR/switch-to-eww.sh" "$TARGET_DIR/"

# Copiar widgets
log "Copiando widgets..."
cp -v "$SOURCE_DIR/widgets/"*.yuck "$TARGET_DIR/widgets/"
cp -v "$SOURCE_DIR/widgets/"*.scss "$TARGET_DIR/widgets/"

# Copiar scripts Python e Bash
log "Copiando scripts..."
cp -v "$SOURCE_DIR/scripts/"*.py "$TARGET_DIR/scripts/"
cp -v "$SOURCE_DIR/scripts/"*.sh "$TARGET_DIR/scripts/"

# Tornar executáveis
log "Configurando permissões..."
chmod +x "$TARGET_DIR/"*.sh
chmod +x "$TARGET_DIR/scripts/"*.py
chmod +x "$TARGET_DIR/scripts/"*.sh

success "Instalação concluída!"
echo ""

# Verificar dependências
log "Verificando dependências..."

if ! command -v eww &> /dev/null; then
    warn "EWW não encontrado! Instale com:"
    echo "  sudo dnf install eww"
fi

python3 -c "from PIL import Image" 2>/dev/null && success "Pillow (PIL) instalado" || warn "Pillow não encontrado! Instale com: sudo dnf install python3-pillow"

echo ""
success "Estrutura instalada em: $TARGET_DIR"
echo ""
echo "Para iniciar os widgets:"
echo "  ~/.config/eww/launch-eww-goetia.sh"
echo ""
echo "⛧ Sicut superius, sic inferius ⛧"
