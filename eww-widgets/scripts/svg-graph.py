#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""svg-graph.py — Gera SVGs dinâmicos para CPU e Rede
Uso: svg-graph.py <cpu|net> [interface]
Saida: /tmp/goetia_graph_cpu.svg ou /tmp/goetia_graph_net.svg
"""
import os, sys, json, time

W, H = 200, 60
MAX_POINTS = 60

CPU_HIST = "/tmp/goetia_cpu_hist.json"
NET_HIST = "/tmp/goetia_net_hist.json"
NET_CACHE = "/tmp/eww-net-wlp5s0.cache"

def load_hist(path):
    try:
        with open(path) as f:
            return json.load(f)
    except:
        return []

def save_hist(path, data):
    with open(path, "w") as f:
        json.dump(data, f)

def get_cpu():
    try:
        with open("/proc/stat") as f:
            line = f.readline()
        fields = list(map(int, line.split()[1:]))
        idle = fields[3]
        total = sum(fields)
        return 100.0 * (1 - idle / total)
    except:
        return 0.0

def get_net(iface="wlp5s0"):
    try:
        rx = int(open(f"/sys/class/net/{iface}/statistics/rx_bytes").read())
        tx = int(open(f"/sys/class/net/{iface}/statistics/tx_bytes").read())
        old_rx, old_tx = 0, 0
        if os.path.exists(NET_CACHE):
            parts = open(NET_CACHE).read().strip().split()
            if len(parts) == 2:
                old_rx, old_tx = int(parts[0]), int(parts[1])
        # KB/s
        down = max(0, rx - old_rx) / 1024
        up = max(0, tx - old_tx) / 1024
        open(NET_CACHE, "w").write(f"{rx} {tx}")
        return up, down
    except:
        return 0.0, 0.0

def svg_polyline(points, color, width=1.5):
    if len(points) < 2:
        return ""
    pts = " ".join(f"{x},{y}" for x, y in points)
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'

def gen_svg_cpu():
    hist = load_hist(CPU_HIST)
    hist.append(get_cpu())
    hist = hist[-MAX_POINTS:]
    save_hist(CPU_HIST, hist)

    if not hist:
        return

    max_val = max(100.0, max(hist))
    n = len(hist)
    step = W / (MAX_POINTS - 1)
    points = [(i * step, H - (v / max_val) * H) for i, v in enumerate(hist[-MAX_POINTS:])]

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <rect width="{W}" height="{H}" fill="#0a0508" opacity="0.6"/>
  <line x1="0" y1="{H/2}" x2="{W}" y2="{H/2}" stroke="#9b59b6" stroke-width="0.5" opacity="0.3"/>
  {svg_polyline(points, '#c4545a', 1.5)}
</svg>'''

    with open("/tmp/goetia_graph_cpu.svg", "w") as f:
        f.write(svg)

def gen_svg_net():
    hist = load_hist(NET_HIST)
    up, down = get_net()
    hist.append([up, down])
    hist = hist[-MAX_POINTS:]
    save_hist(NET_HIST, hist)

    if not hist:
        return

    max_val = max(1.0, max(max(u, d) for u, d in hist))
    n = len(hist)
    step = W / (MAX_POINTS - 1)
    points_up = [(i * step, H - (u / max_val) * H) for i, (u, d) in enumerate(hist)]
    points_down = [(i * step, H - (d / max_val) * H) for i, (u, d) in enumerate(hist)]

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <rect width="{W}" height="{H}" fill="#0a0508" opacity="0.6"/>
  <line x1="0" y1="{H/2}" x2="{W}" y2="{H/2}" stroke="#9b59b6" stroke-width="0.5" opacity="0.3"/>
  {svg_polyline(points_up, '#9b59b6', 1.2)}
  {svg_polyline(points_down, '#4b9fd5', 1.2)}
</svg>'''

    with open("/tmp/goetia_graph_net.svg", "w") as f:
        f.write(svg)

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "cpu"
    if mode == "cpu":
        gen_svg_cpu()
    elif mode == "net":
        gen_svg_net()
