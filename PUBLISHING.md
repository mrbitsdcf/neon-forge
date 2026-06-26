# Publishing Neon Forge

This repository is structured so its contents can be placed directly at the root of a public GitHub repository.

## 1. Create the GitHub repository

Suggested repository name:

```text
neon-forge
```

Push the contents of this directory to the default branch. The following files must remain at repository root:

```text
manifest.json
theme.css
README.md
LICENSE
screenshot.png
```

## 2. Verify the release

Run:

```bash
python3 scripts/validate_theme.py
```

Confirm that:

- `manifest.json` contains version `1.0.6`;
- the theme name is exactly `Neon Forge`;
- `screenshot.png` is `512 × 288` and uses a 16:9 aspect ratio;
- both dark and light modes were tested;
- the repository is public;
- the README and screenshots represent the current release.

## 3. Prepare the Obsidian directory entry

Open `submission/community-css-themes-entry.json` and replace:

```text
GITHUB_OWNER/neon-forge
```

with the final GitHub owner and repository name.

Do not add a `branch` property unless the Obsidian submission rules explicitly require one at submission time.

## 4. Submit to the Obsidian Community directory

1. Fork `obsidianmd/obsidian-releases` on GitHub.
2. Add the prepared object to the end of `community-css-themes.json`.
3. Use the pull request body in `submission/pull-request-body.md`.
4. Use this pull request title:

   ```text
   Add theme: Neon Forge
   ```

5. Wait for automated validation and address any reported issue in the same pull request.

## 5. Release maintenance

For each new release:

1. Update `manifest.json`.
2. Update `versions.json` if compatibility changes.
3. Update `CHANGELOG.md`.
4. Run the validation script.
5. Tag the release using semantic versioning, for example:

   ```bash
   git tag 1.0.6
   git push origin 1.0.6
   ```

6. Update screenshots if the visual appearance changed materially.
