#!/bin/bash
# Menu de contexto para widgets EWW
# Uso: Clique direito no widget para abrir este menu

MENU_ITEMS=(
    "🎨 Configurar Widgets"
    "📍 Reposicionar Automático"
    "🔄 Recarregar EWW"
    "⛧ Sobre"
)

choice=$(zenity --list \
    --title="⛧ EWW Menu ⛧" \
    --text="Escolha uma opção:" \
    --column="Opção" \
    "${MENU_ITEMS[@]}" \
    --height=250 --width=300 \
    --ok-label="Selecionar" --cancel-label="Fechar" 2>/dev/null)

case "$choice" in
    "🎨 Configurar Widgets")
        ~/GoetiaTec/eww-widgets/config/eww-config-ui.sh
        ;;
    "📍 Reposicionar Automático")
        # Reposicionar widgets para posições padrão
        zenity --question --text="Reposicionar widgets para posições padrão?" --ok-label="Sim" --cancel-label="Não" 2>/dev/null
        if [ $? -eq 0 ]; then
            # Restaurar configuração padrão
            cp ~/GoetiaTec/eww-widgets/config/widgets-config.json.backup ~/GoetiaTec/eww-widgets/config/widgets-config.json 2>/dev/null || true
            
            # Aplicar padrões
            sed -i 's/:x "[0-9]*px"/:x "1296px"/' ~/.config/eww/widgets/systema.yuck
            sed -i 's/:y "[0-9]*px"/:y "755px"/' ~/.config/eww/widgets/systema.yuck
            sed -i 's/:x "[0-9]*px"/:x "1296px"/' ~/.config/eww/widgets/temporal.yuck
            sed -i 's/:y "[0-9]*px"/:y "2px"/' ~/.config/eww/widgets/temporal.yuck
            
            eww reload 2>/dev/null
            zenity --info --text="✅ Widgets reposicionados!" 2>/dev/null
        fi
        ;;
    "🔄 Recarregar EWW")
        eww reload 2>/dev/null
        zenity --notification --text="EWW recarregado!" 2>/dev/null
        ;;
    "⛧ Sobre")
        zenity --info --text="EWW Widget Configurator v1.0\n\nTecno-Goetia Edition\n\n⛧ Sicut superius, sic inferius ⛧" 2>/dev/null
        ;;
esac
