#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# ◆ EWW WIDGET CONFIGURATOR — Interface gráfica para ajustar widgets ◆
# ═══════════════════════════════════════════════════════════════════════════

CONFIG_FILE="$HOME/GoetiaTec/eww-widgets/config/widgets-config.json"
WIDGETS_DIR="$HOME/.config/eww/widgets"

cd "$HOME/GoetiaTec/eww-widgets"

# Função para mostrar menu principal
show_main_menu() {
    choice=$(zenity --list \
        --title="⛧ EWW Widget Configurator ⛧" \
        --text="Escolha um widget para configurar:" \
        --column="Widget" --column="Posição" --column="Tamanho" \
        "Systema Solare" "$(jq -r '.widgets.systema | "x=\(.x), y=\(.y)"' "$CONFIG_FILE")" "$(jq -r '.widgets.systema | "\(.width)x\(.height)"' "$CONFIG_FILE")" \
        "Temporalis" "$(jq -r '.widgets.temporal | "x=\(.x), y=\(.y)"' "$CONFIG_FILE")" "$(jq -r '.widgets.temporal | "\(.width)x\(.height)"' "$CONFIG_FILE")" \
        --height=250 --width=450 \
        --ok-label="Configurar" --cancel-label="Sair" 2>/dev/null)
    
    if [ $? -ne 0 ]; then
        exit 0
    fi
    
    if [ "$choice" = "Systema Solare" ]; then
        configure_widget "systema"
    elif [ "$choice" = "Temporalis" ]; then
        configure_widget "temporal"
    fi
}

# Função para configurar widget específico
configure_widget() {
    local widget="$1"
    local name=$(jq -r ".widgets.$widget.name" "$CONFIG_FILE")
    
    # Obter valores atuais
    local current_x=$(jq -r ".widgets.$widget.x" "$CONFIG_FILE")
    local current_y=$(jq -r ".widgets.$widget.y" "$CONFIG_FILE")
    local current_width=$(jq -r ".widgets.$widget.width" "$CONFIG_FILE")
    local current_height=$(jq -r ".widgets.$widget.height" "$CONFIG_FILE")
    
    # Form para edição
    form_data=$(zenity --forms \
        --title="⛧ Configurar: $name ⛧" \
        --text="Ajuste a posição e tamanho do widget:" \
        --add-entry="Posição X (0-1920):" "$current_x" \
        --add-entry="Posição Y (0-1080):" "$current_y" \
        --add-entry="Largura:" "$current_width" \
        --add-entry="Altura:" "$current_height" \
        --ok-label="Aplicar" --cancel-label="Voltar" \
        --height=300 --width=400 2>/dev/null)
    
    if [ $? -ne 0 ]; then
        show_main_menu
        return
    fi
    
    # Parse dos dados do formulário
    local new_x=$(echo "$form_data" | cut -d'|' -f1)
    local new_y=$(echo "$form_data" | cut -d'|' -f2)
    local new_width=$(echo "$form_data" | cut -d'|' -f3)
    local new_height=$(echo "$form_data" | cut -d'|' -f4)
    
    # Validar números
    if ! [[ "$new_x" =~ ^[0-9]+$ ]] || ! [[ "$new_y" =~ ^[0-9]+$ ]] || \
       ! [[ "$new_width" =~ ^[0-9]+$ ]] || ! [[ "$new_height" =~ ^[0-9]+$ ]]; then
        zenity --error --text="❌ Valores inválidos! Use apenas números." 2>/dev/null
        configure_widget "$widget"
        return
    fi
    
    # Atualizar configuração
    jq ".widgets.$widget.x = $new_x | .widgets.$widget.y = $new_y | .widgets.$widget.width = $new_width | .widgets.$widget.height = $new_height" "$CONFIG_FILE" > "$CONFIG_FILE.tmp" && mv "$CONFIG_FILE.tmp" "$CONFIG_FILE"
    
    # Aplicar mudanças
    apply_config "$widget" "$new_x" "$new_y" "$new_width" "$new_height"
    
    zenity --info --text="✅ Configuração aplicada!\n\n$name:\n• Posição: x=$new_x, y=$new_y\n• Tamanho: ${new_width}x${new_height}" 2>/dev/null
    
    show_main_menu
}

# Função para aplicar configuração aos arquivos .yuck
apply_config() {
    local widget="$1"
    local x="$2"
    local y="$3"
    local width="$4"
    local height="$5"
    
    local yuck_file="$WIDGETS_DIR/$widget.yuck"
    
    # Atualizar arquivo .yuck com novos valores
    sed -i "s/:x \"[0-9]*px\"/:x \"${x}px\"/" "$yuck_file"
    sed -i "s/:y \"[0-9]*px\"/:y \"${y}px\"/" "$yuck_file"
    sed -i "s/:width \"[0-9]*px\"/:width \"${width}px\"/" "$yuck_file"
    sed -i "s/:height \"[0-9]*px\"/:height \"${height}px\"/" "$yuck_file"
    
    # Recarregar EWW
    if command -v eww >/dev/null 2>&1; then
        eww reload >/dev/null 2>&1
    fi
}

# Verificar dependências
if ! command -v zenity >/dev/null 2>&1; then
    echo "❌ zenity não instalado!"
    echo "Instale com: sudo dnf install zenity"
    exit 1
fi

if ! command -v jq >/dev/null 2>&1; then
    echo "❌ jq não instalado!"
    echo "Instale com: sudo dnf install jq"
    exit 1
fi

# Iniciar
show_main_menu
