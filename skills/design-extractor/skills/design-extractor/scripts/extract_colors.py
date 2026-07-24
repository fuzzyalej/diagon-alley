#!/usr/bin/env python3
"""
Extract and rank colors from CSS for design analysis.
Usage: python3 extract_colors.py <path-to-css-file>

Outputs a ranked color report to stdout, covering:
- Hex colors (#rrggbb, #rgb)
- rgb/rgba values
- hsl/hsla values
- CSS custom properties (--variable: #color)
"""

import sys
import re
from collections import Counter

def normalize_hex(h):
    """Expand shorthand hex to 6-digit."""
    h = h.strip("#").lower()
    if len(h) == 3:
        h = "".join(c*2 for c in h)
    return "#" + h

def hex_to_rgb(h):
    h = h.strip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def color_category(h):
    """Rough category for a hex color."""
    r, g, b = hex_to_rgb(h)
    brightness = (r * 299 + g * 587 + b * 114) / 1000
    saturation = max(r, g, b) - min(r, g, b)
    
    if brightness > 240:
        return "near-white"
    elif brightness < 20:
        return "near-black"
    elif saturation < 15:
        if brightness > 180:
            return "light-gray"
        elif brightness > 80:
            return "mid-gray"
        else:
            return "dark-gray"
    elif r > g and r > b:
        return "red/warm"
    elif g > r and g > b:
        return "green"
    elif b > r and b > g:
        return "blue/cool"
    elif r > 180 and g > 180 and b < 100:
        return "yellow"
    else:
        return "mixed/accent"

def main():
    if len(sys.argv) < 2:
        print("Usage: extract_colors.py <css-file>")
        sys.exit(1)

    with open(sys.argv[1]) as f:
        css = f.read()

    # 1. Extract CSS custom properties with color values
    css_vars = {}
    var_pattern = re.compile(r'(--[\w-]+)\s*:\s*(#[0-9a-fA-F]{3,8}|rgba?\([^)]+\)|hsla?\([^)]+\))')
    for match in var_pattern.finditer(css):
        name, value = match.group(1), match.group(2)
        css_vars[name] = value

    # 2. Extract all hex colors
    hex_colors = re.findall(r'#[0-9a-fA-F]{3,8}\b', css)
    normalized = [normalize_hex(h) for h in hex_colors if len(h) in (4, 7, 9)]
    hex_counter = Counter(normalized)

    # 3. Extract all rgba() values
    rgba_colors = re.findall(r'rgba?\([^)]+\)', css)
    rgba_counter = Counter(rgba_colors)

    # 4. Print report
    print("=" * 60)
    print("COLOR ANALYSIS REPORT")
    print("=" * 60)
    
    print(f"\nTotal unique hex colors: {len(hex_counter)}")
    print(f"Total hex occurrences: {sum(hex_counter.values())}")
    
    print("\n--- TOP HEX COLORS (by frequency) ---")
    for color, count in hex_counter.most_common(30):
        cat = color_category(color)
        print(f"  {color}  ({count:3}x)  [{cat}]")

    print("\n--- CSS CUSTOM PROPERTIES WITH COLORS ---")
    if css_vars:
        for name, value in list(css_vars.items())[:40]:
            print(f"  {name}: {value}")
    else:
        print("  (none found)")

    print("\n--- TOP rgba() VALUES (by frequency) ---")
    for color, count in rgba_counter.most_common(20):
        print(f"  {color}  ({count}x)")

    # 5. Group by category
    print("\n--- COLORS BY CATEGORY ---")
    by_cat = {}
    for color, count in hex_counter.most_common():
        cat = color_category(color)
        if cat not in by_cat:
            by_cat[cat] = []
        by_cat[cat].append((color, count))
    
    for cat, colors in sorted(by_cat.items()):
        top = ", ".join(f"{c[0]}({c[1]}x)" for c in colors[:5])
        print(f"  {cat:15}: {top}")

    # 6. Likely background/text/accent candidates
    print("\n--- LIKELY ROLES (top candidates) ---")
    near_white = [c for c, _ in hex_counter.most_common() if color_category(c) == "near-white"][:3]
    near_black = [c for c, _ in hex_counter.most_common() if color_category(c) == "near-black"][:3]
    dark_gray  = [c for c, _ in hex_counter.most_common() if color_category(c) == "dark-gray"][:3]
    accents    = [c for c, _ in hex_counter.most_common() if color_category(c) in ("blue/cool", "red/warm", "mixed/accent")][:5]
    
    print(f"  Backgrounds (near-black/dark): {near_black} {dark_gray[:2]}")
    print(f"  Text (near-white/light):       {near_white}")
    print(f"  Accent colors:                 {accents}")

if __name__ == "__main__":
    main()
