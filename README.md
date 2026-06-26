# Neon Forge

A dark, code-editor-inspired theme for Obsidian with neon accents, a Monokai-influenced content surface, responsive full-width notes, and an interface that always prefers **JetBrains Mono** with monospace-only fallbacks.

![Neon Forge theme preview](screenshot.png)

## Highlights

- JetBrains Mono across the interface, editor, reading view, tables, menus, settings, and sidebars.
- Monospace-only fallback stack when JetBrains Mono is unavailable.
- Dark editor chrome with neon green, cyan, yellow, orange, pink, and violet accents.
- Full-width responsive note rendering.
- Responsive tables with horizontal fallback on narrow screens.
- Refined heading hierarchy, spacing, code blocks, callouts, media, and ultra-wide layouts.
- Standardized dropdowns and form controls.
- Dark mode and a hybrid light mode with light sidebars and a dark note surface.
- Optional color customization through the Style Settings community plugin.

## Screenshots

### Full-width reading view

![Full-width reading view](screenshots/full-width-reading-view.png)

### Responsive content detail

![Responsive reading view](screenshots/responsive-reading-view.png)

### Appearance settings

![Appearance settings](screenshots/appearance-settings.png)

## Font behavior

Neon Forge uses the following monospace-only stack:

```css
"JetBrains Mono",
"JetBrainsMono Nerd Font Mono",
"JetBrainsMono Nerd Font",
ui-monospace,
SFMono-Regular,
Menlo,
Monaco,
Consolas,
"Liberation Mono",
"DejaVu Sans Mono",
"Courier New",
monospace
```

For the intended appearance, install JetBrains Mono on the operating system. The theme does not download or bundle external font files.

On Linux, verify the selected font with:

```bash
fc-match "JetBrains Mono"
```

## Manual installation

1. Download or clone this repository.
2. Create the theme directory inside your vault:

   ```text
   <vault>/.obsidian/themes/Neon Forge/
   ```

3. Copy these files into it:

   ```text
   manifest.json
   theme.css
   versions.json
   ```

4. Open **Settings → Appearance → Themes** in Obsidian.
5. Select **Neon Forge**.
6. If the previous CSS remains cached, switch to another theme and back, or restart Obsidian.

## Linux and macOS installation script

```bash
chmod +x install.sh
./install.sh "/absolute/path/to/your/vault"
```

## Community theme installation

After the theme is accepted into the Obsidian Community directory:

1. Open **Settings → Appearance**.
2. Select **Manage** under Themes.
3. Search for **Neon Forge**.
4. Install and use the theme.

## Repository structure

```text
.
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── workflows/
├── screenshots/
├── scripts/
├── submission/
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── PUBLISHING.md
├── README.md
├── SECURITY.md
├── install.sh
├── manifest.json
├── screenshot.png
├── theme.css
└── versions.json
```

## Validate locally

```bash
python3 scripts/validate_theme.py
```

or:

```bash
make validate
```

## Publishing

See [PUBLISHING.md](PUBLISHING.md) for the GitHub and Obsidian Community directory workflow. The `submission/` directory contains a prepared entry and pull request body template.

## Compatibility

- Minimum Obsidian version declared by the theme: `1.0.0`.
- Supported color modes: dark and light.
- Desktop and mobile layouts are styled responsively.

## Author

**MrBiTs**  
[mrbits@mrbits.com.br](mailto:mrbits@mrbits.com.br)

## License

Released under the [MIT License](LICENSE).
