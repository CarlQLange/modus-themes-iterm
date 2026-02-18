# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Is

iTerm2 color schemes (.itermcolors) for all 8 Modus theme variants, generated from the upstream modus-themes.el using the base24 color slot mapping.

## Regenerating Themes

```
python3 generate.py
```

This parses `modus-themes.el` (vendored from [protesilaos/modus-themes](https://github.com/protesilaos/modus-themes)) and outputs 8 `.itermcolors` files.

To update to a newer modus-themes version, re-download `modus-themes.el` from upstream and rerun the generator.

## Architecture

`generate.py` does everything:
1. Parses elisp `defconst` palette blocks via regex to extract `(name "#hex")` pairs
2. Maps modus palette colors to base24 slots (base00-base17)
3. Maps base24 slots to iTerm2 keys following the [base24-iterm2 mustache template](https://github.com/Base24/base24-iterm2)
4. Emits XML plist `.itermcolors` files

Key mapping decisions:
- Normal ANSI colors (1-6) use modus base accents: `red`, `green`, `yellow`, `blue`, `magenta-cooler`, `cyan`
- Bright ANSI colors (9-14) use `-intense` variants (the base24-exclusive slots)
- Selection uses `border` (base03 convention) rather than modus `bg-region`
- Cursor always uses `fg-main` (base05) rather than the per-variant cursor color from modus

## License

GPLv3+ (derived from modus-themes). Base24 spec/template is MIT.
