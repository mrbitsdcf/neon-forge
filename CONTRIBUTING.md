# Contributing

Contributions and issue reports are welcome.

## Development setup

1. Fork and clone the repository.
2. Copy or symlink the repository into a test vault:

   ```text
   <test-vault>/.obsidian/themes/Neon Forge/
   ```

3. Select Neon Forge in **Settings → Appearance**.
4. Edit `theme.css` and reload the theme after changes.
5. Run validation:

   ```bash
   python3 scripts/validate_theme.py
   ```

## Pull requests

- Keep changes focused.
- Test dark and light modes.
- Test Reading view and Live Preview.
- Test a narrow window and a large desktop window.
- Update `CHANGELOG.md` when behavior changes.
- Update screenshots when visual changes are substantial.
- Keep all external assets local to the repository.

## Style guidance

- Prefer Obsidian CSS variables when practical.
- Avoid expensive selectors.
- Do not add remote font or image dependencies.
- Preserve the monospace-only font policy.
- Preserve accessibility and readable contrast.
