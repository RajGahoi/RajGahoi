#!/usr/bin/env python3
"""Recolour the generated Pac-Man contribution SVG to the ivory / gold palette.

Usage: python3 scripts/recolor_pacman.py <input.svg> <output.svg>
Run it on the LIGHT-theme file (pacman-contribution-graph.svg).
"""
import re, sys, colorsys

EXACT = {  # GitHub light theme -> ivory palette
    "#ffffff": "#f8f4ea",   # background / eyes
    "#ebedf0": "#e9e0ca",   # empty cells
    "#9be9a8": "#e2c57a",   # level 1
    "#40c463": "#cfa95a",   # level 2
    "#30a14e": "#b38838",   # level 3
    "#216e39": "#8e6420",   # level 4
    "#000000": "#a07c38",   # walls
    "#57606a": "#6c6556",   # month labels
}
GOLD = ["#e2c57a", "#cfa95a", "#b38838", "#8e6420"]

def to_rgb(h):
    h = h.lstrip("#")
    if len(h) == 3: h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def to_hex(r, g, b): return "#%02x%02x%02x" % tuple(round(v * 255) for v in (r, g, b))

def remap(h):
    k = h.lower()
    if len(k) == 4: k = "#" + "".join(c * 2 for c in k[1:])
    if k in EXACT: return EXACT[k]
    r, g, b = to_rgb(k)
    hh, l, s = colorsys.rgb_to_hls(r, g, b); hh *= 360
    if 80 <= hh <= 175 and s > 0.25 and 0.1 < l < 0.9:        # any other green -> gold ramp
        return GOLD[min(3, int((1 - l) * 4.4))] if l < 0.95 else GOLD[0]
    if s > 0.55:                                               # ghosts etc: soften slightly
        r2, g2, b2 = colorsys.hls_to_rgb(hh / 360, min(l * 1.02, 0.9), s * 0.78)
        return to_hex(r2, g2, b2)
    return k

def main(src, dst):
    svg = open(src, encoding="utf-8").read()
    svg = re.sub(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", lambda m: remap(m.group(0)), svg)
    open(dst, "w", encoding="utf-8").write(svg)
    print("wrote", dst)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
