# port of the Modus Themes for iTerm2

I love the Modus themes by Prot for emacs. I like iTerm2. here, they are friends, running around in beautiful, high-contrast harmony. the colours are taken direct from modus-themes.el.

This was entirely vibe coded by Claude with only the most marginal of oversight from me. If these itermcolors files somehow eat your dog, that would be surprising, but take note.

As the themes are GPL, this is GPL, for whatever that means for vibe-coded stuff. Can I even release code I haven't looked at under GPL? If I think about it too long the abyss will start to stare back.

Heartfelt thanks from me to Prot for these themes.

---

*from here, the readme is written by claude. ignore or don't at your leisure*

## Themes

| Theme | Type |
|-------|------|
| modus-operandi | Light |
| modus-operandi-tinted | Light (warm) |
| modus-operandi-deuteranopia | Light (red-green colour vision deficiency) |
| modus-operandi-tritanopia | Light (blue-yellow colour vision deficiency) |
| modus-vivendi | Dark |
| modus-vivendi-tinted | Dark (tinted) |
| modus-vivendi-deuteranopia | Dark (red-green colour vision deficiency) |
| modus-vivendi-tritanopia | Dark (blue-yellow colour vision deficiency) |

## Installation

Double-click any `.itermcolors` file, or import via iTerm2 → Preferences → Profiles → Colors → Color Presets → Import.

## Regenerating

```
python3 generate.py
```

The colour mapping follows the [base24](https://github.com/tinted-theming/base24/) spec, giving distinct bright ANSI colour variants rather than duplicating the normal ones.

## Credits

- [Protesilaos Stavrou](https://protesilaos.com/) — Modus themes (GPLv3+)
- [Base24 / tinted-theming](https://github.com/tinted-theming/base24/) — colour scheme spec and iTerm2 template mapping (MIT)
