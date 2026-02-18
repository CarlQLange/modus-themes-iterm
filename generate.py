#!/usr/bin/env python3
"""Generate iTerm2 .itermcolors files from modus-themes.el palettes.

Maps modus theme colors to iTerm2's ANSI color slots following the base24
mapping convention, producing full 24-color terminal themes.
"""

import re
from pathlib import Path

ELISP_FILE = Path(__file__).parent / "modus-themes.el"

THEMES = {
    "modus-operandi": "modus-themes-operandi-palette",
    "modus-operandi-tinted": "modus-themes-operandi-tinted-palette",
    "modus-operandi-deuteranopia": "modus-themes-operandi-deuteranopia-palette",
    "modus-operandi-tritanopia": "modus-themes-operandi-tritanopia-palette",
    "modus-vivendi": "modus-themes-vivendi-palette",
    "modus-vivendi-tinted": "modus-themes-vivendi-tinted-palette",
    "modus-vivendi-deuteranopia": "modus-themes-vivendi-deuteranopia-palette",
    "modus-vivendi-tritanopia": "modus-themes-vivendi-tritanopia-palette",
}


def hex_to_rgb(h: str) -> tuple[float, float, float]:
    h = h.lstrip("#")
    return (int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0)


def parse_palette(text: str, const_name: str) -> dict[str, str]:
    """Extract (name "#hex") pairs from a defconst block."""
    # Find the start of this defconst
    start = text.find(f"(defconst {const_name}")
    if start == -1:
        raise ValueError(f"Could not find {const_name}")

    # Find the matching closing - scan for the next defconst or end
    # Just grab a generous chunk after start
    chunk = text[start:start + 5000]

    palette = {}
    for m in re.finditer(r'\((\S+)\s+"(#[0-9a-fA-F]{6})"\)', chunk):
        palette[m.group(1)] = m.group(2)
    return palette


def is_dark(palette: dict[str, str]) -> bool:
    r, g, b = hex_to_rgb(palette["bg-main"])
    luminance = 0.299 * r + 0.587 * g + 0.114 * b
    return luminance < 0.5


def build_iterm_colors(palette: dict[str, str], theme_name: str) -> dict[str, tuple[float, float, float]]:
    """Map modus palette to iTerm2 keys following the base24-iterm2 template.

    Base24 slot -> iTerm2 key (from the mustache template):
      base00 -> Background
      base01 -> Ansi 0, Cursor Text
      base02 -> Ansi 8
      base03 -> Selection
      base05 -> Foreground, Bold, Cursor, Selected Text
      base06 -> Ansi 7
      base07 -> Ansi 15
      base08 -> Ansi 1  (red)
      base09 -> Ansi 3  (orange/yellow)
      base0B -> Ansi 2  (green)
      base0C -> Ansi 6  (cyan)
      base0D -> Ansi 4  (blue)
      base0E -> Ansi 5  (magenta)
      base12 -> Ansi 9  (bright red)
      base13 -> Ansi 11 (bright yellow)
      base14 -> Ansi 10 (bright green)
      base15 -> Ansi 14 (bright cyan)
      base16 -> Ansi 12 (bright blue)
      base17 -> Ansi 13 (bright magenta)

    Modus palette -> base24 slot mapping:
      base00 = bg-main
      base01 = bg-dim
      base02 = bg-active
      base03 = border          (comments/invisibles gray)
      base04 = fg-dim
      base05 = fg-main
      base06 = fg-alt
      base07 = fg-main         (brightest foreground - modus has no brighter)
      base08 = red
      base09 = yellow          (orange slot - modus yellow serves this role)
      base0A = yellow-cooler   (unused by iterm template but part of base24)
      base0B = green
      base0C = cyan
      base0D = blue
      base0E = magenta-cooler  (purple/magenta)
      base0F = yellow-faint    (brown - unused by iterm template)
      base10 = bg-inactive     (darker bg - unused by iterm template)
      base11 = bg-main         (darkest bg - unused by iterm template)
      base12 = red-intense     (bright red)
      base13 = yellow-intense  (bright yellow)
      base14 = green-intense   (bright green)
      base15 = cyan-intense    (bright cyan)
      base16 = blue-intense    (bright blue)
      base17 = magenta-intense (bright magenta)
    """
    dark = is_dark(palette)

    # base24 slots mapped from modus palette
    base = {
        "00": palette["bg-main"],
        "01": palette["bg-dim"],
        "02": palette["bg-active"],
        "03": palette["border"],
        "04": palette["fg-dim"],
        "05": palette["fg-main"],
        "06": palette["fg-alt"],
        "07": palette["fg-main"],
        "08": palette["red"],
        "09": palette["yellow"],
        "0B": palette["green"],
        "0C": palette["cyan"],
        "0D": palette["blue"],
        "0E": palette["magenta-cooler"],
        "12": palette["red-intense"],
        "13": palette["yellow-intense"],
        "14": palette["green-intense"],
        "15": palette["cyan-intense"],
        "16": palette["blue-intense"],
        "17": palette["magenta-intense"],
    }

    # Follow the base24-iterm2 mustache template exactly
    return {
        "Ansi 0 Color": hex_to_rgb(base["01"]),
        "Ansi 1 Color": hex_to_rgb(base["08"]),
        "Ansi 2 Color": hex_to_rgb(base["0B"]),
        "Ansi 3 Color": hex_to_rgb(base["09"]),
        "Ansi 4 Color": hex_to_rgb(base["0D"]),
        "Ansi 5 Color": hex_to_rgb(base["0E"]),
        "Ansi 6 Color": hex_to_rgb(base["0C"]),
        "Ansi 7 Color": hex_to_rgb(base["06"]),
        "Ansi 8 Color": hex_to_rgb(base["02"]),
        "Ansi 9 Color": hex_to_rgb(base["12"]),
        "Ansi 10 Color": hex_to_rgb(base["14"]),
        "Ansi 11 Color": hex_to_rgb(base["13"]),
        "Ansi 12 Color": hex_to_rgb(base["16"]),
        "Ansi 13 Color": hex_to_rgb(base["17"]),
        "Ansi 14 Color": hex_to_rgb(base["15"]),
        "Ansi 15 Color": hex_to_rgb(base["07"]),
        "Background Color": hex_to_rgb(base["00"]),
        "Bold Color": hex_to_rgb(base["05"]),
        "Cursor Color": hex_to_rgb(base["05"]),
        "Cursor Text Color": hex_to_rgb(base["01"]),
        "Foreground Color": hex_to_rgb(base["05"]),
        "Selected Text Color": hex_to_rgb(base["05"]),
        "Selection Color": hex_to_rgb(base["03"]),
    }


def color_dict_xml(key: str, r: float, g: float, b: float) -> str:
    return f"""\t<key>{key}</key>
\t<dict>
\t\t<key>Color Space</key>
\t\t<string>sRGB</string>
\t\t<key>Blue Component</key>
\t\t<real>{b}</real>
\t\t<key>Green Component</key>
\t\t<real>{g}</real>
\t\t<key>Red Component</key>
\t\t<real>{r}</real>
\t</dict>"""


# Match the key order from the base24-iterm2 template
ITERM_KEY_ORDER = [
    "Ansi 0 Color", "Ansi 1 Color", "Ansi 10 Color", "Ansi 11 Color",
    "Ansi 12 Color", "Ansi 13 Color", "Ansi 14 Color", "Ansi 15 Color",
    "Ansi 2 Color", "Ansi 3 Color", "Ansi 4 Color", "Ansi 5 Color",
    "Ansi 6 Color", "Ansi 7 Color", "Ansi 8 Color", "Ansi 9 Color",
    "Background Color", "Bold Color", "Cursor Color", "Cursor Text Color",
    "Foreground Color", "Selected Text Color", "Selection Color",
]


def generate_itermcolors(colors: dict[str, tuple[float, float, float]], theme_name: str) -> str:
    entries = []
    for key in ITERM_KEY_ORDER:
        r, g, b = colors[key]
        entries.append(color_dict_xml(key, r, g, b))

    slug = theme_name.lower().replace(" ", "-")
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<!--
\tTheme: {theme_name}
\tAuthor: Protesilaos Stavrou (iTerm2 port)
\tsemanticClass: theme.base24.{slug}
-->
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
{chr(10).join(entries)}
</dict>
</plist>
"""


def main():
    text = ELISP_FILE.read_text()
    out_dir = Path(__file__).parent

    for theme_name, const_name in THEMES.items():
        palette = parse_palette(text, const_name)
        colors = build_iterm_colors(palette, theme_name)
        xml = generate_itermcolors(colors, theme_name)
        out_path = out_dir / f"{theme_name}.itermcolors"
        out_path.write_text(xml)
        print(f"Generated {out_path.name}")


if __name__ == "__main__":
    main()
