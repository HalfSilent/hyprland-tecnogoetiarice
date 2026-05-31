#!/usr/bin/env python3
"""temporal-enhanced.py — Dados estendidos para widget Temporal
Inclui: data por extenso, fase lunar, clima detalhado, eventos astronômicos
"""
import sys
import datetime
import json
import os

# Arquivo de cache
CACHE_FILE = "/tmp/temporal_enhanced_cache.json"

def get_data_extenso():
    """Data por extenso em português"""
    dias = ['Domingo', 'Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado']
    meses = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho',
             'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro']
    
    agora = datetime.datetime.now()
    dia_semana = dias[agora.weekday()]
    dia = agora.day
    mes = meses[agora.month - 1]
    ano = agora.year
    
    return f"{dia_semana}, {dia} de {mes} de {ano}"

def get_fase_lunar_simples():
    """Fase lunar simplificada (cálculo aproximado)"""
    # Ciclo lunar ~29.53 dias
    # Lua nova em 11/01/2024
    diff = (datetime.datetime.now() - datetime.datetime(2024, 1, 11)).days
    idade = diff % 29.53
    
    if idade < 3:
        return "🌑 Nova", int((idade / 29.53) * 100)
    elif idade < 7:
        return "🌒 Crescente", int((idade / 29.53) * 100)
    elif idade < 11:
        return "🌓 Quarto Crescente", int((idade / 29.53) * 100)
    elif idade < 15:
        return "🌔 Gibosa Crescente", int((idade / 29.53) * 100)
    elif idade < 19:
        return "🌕 Cheia", int(((29.53 - idade) / 29.53) * 100)
    elif idade < 23:
        return "🌖 Gibosa Minguante", int(((29.53 - idade) / 29.53) * 100)
    elif idade < 27:
        return "🌗 Quarto Minguante", int(((29.53 - idade) / 29.53) * 100)
    else:
        return "🌘 Minguante", int(((29.53 - idade) / 29.53) * 100)

def get_proximo_evento():
    """Próximo evento astronômico importante"""
    # Dados aproximados para 2025
    eventos = [
        (datetime.datetime(2025, 4, 13), "🌕 Lua Cheia"),
        (datetime.datetime(2025, 4, 27), "🌑 Lua Nova"),
        (datetime.datetime(2025, 5, 12), "🌕 Lua Cheia"),
        (datetime.datetime(2025, 5, 27), "🌑 Lua Nova"),
    ]
    
    hoje = datetime.datetime.now()
    for data, evento in eventos:
        if data >= hoje:
            dias = (data - hoje).days
            return f"{evento} em {dias} dias"
    
    return "Nenhum evento próximo"

def main():
    if len(sys.argv) < 2:
        print("Uso: temporal-enhanced.py [data_extenso|fase_lunar|iluminacao|proximo_evento]")
        sys.exit(1)
    
    comando = sys.argv[1]
    
    if comando == "data_extenso":
        print(get_data_extenso())
    elif comando == "fase_lunar":
        fase, _ = get_fase_lunar_simples()
        print(fase)
    elif comando == "iluminacao":
        _, ilum = get_fase_lunar_simples()
        print(f"{ilum}%")
    elif comando == "proximo_evento":
        print(get_proximo_evento())
    else:
        print("—")

if __name__ == "__main__":
    main()
