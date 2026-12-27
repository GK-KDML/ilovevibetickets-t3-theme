# I Love Vibe Tickets — T3 Code Theme

Custom T3 Code theme (`ilovevibetickets`) built from the **I Love Vibe Tickets** style guide.

## Structure

- `build_theme.py` — generates `dist/ilovevibetickets.json` and installs it to `~/.t3/userdata/themes/ilovevibetickets.json` (pass `--no-install` to write `dist/` only).
- `theme-v2-backup.json` — base color roles and light/dark variants template.
- `fonts/` — original variable fonts (`Space Grotesk`, `JetBrains Mono`, `Inter-Variable.ttf`).
- `fonts-sub2/` — subsetted fonts embedded as base64 in the theme CSS to fit within T3 Code's 100,000-character CSS limit.
- `icon/` — the 8 per-model composer corner marks (`claude`, `gpt`, `gemini`, `grok`, `zai`, `qwen`, `factory`, `antigravity`) as 96px WebP + clean source PNGs.
- `icon/antigravity-src/` — source script and stipple variants for the custom Antigravity arch mark.
- `dist/ilovevibetickets.json` — built theme file.
- `build_inter.py` — builds the **I Love Vibe Tickets Design** version from `dist/ilovevibetickets.json`. It never installs it.
- `dist/ilovevibetickets-inter.json` — built Design version: Inter for all text except code blocks, larger chat text and darker dark mode.
- `How to install.txt` — end-user install instructions bundled into the release ZIP.
- `scripts/package_zip.sh` — builds the distributable `I Love Vibe Tickets theme.zip` bundle.
- `reference/` — `theme.css` / `tokens.css` from `simonbloom/ilovevibetickets` and `asar.py` for inspecting T3 Code's client bundle.

## Build & reload

```bash
python3 build_theme.py
```

Run `python3 build_inter.py` afterwards to update the Design version, then copy `dist/ilovevibetickets-inter.json` to `~/.t3/userdata/themes/` to install it.

Then reload the theme in T3 Code (reselect **I Love Vibe Tickets** in **Settings → Appearance**, or call `t3_theme_set` with `{"themeId": "ilovevibetickets"}`).

Keep an eye on the printed `css chars` count — T3 Code enforces a **100,000-character** CSS limit.

## Packaging & publishing

```bash
./scripts/package_zip.sh
```

Published live at `https://ilovevibecoding.com/themes/t3-code-theme` (repo `GK-KDML/ilovevibecoding.com`).
