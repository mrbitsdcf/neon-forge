#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "manifest.json",
    "theme.css",
    "README.md",
    "LICENSE",
    "screenshot.png",
]


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def png_dimensions(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        fail(f"{path.name} is not a PNG file")
    if data[12:16] != b"IHDR":
        fail(f"{path.name} has no PNG IHDR header")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def main() -> None:
    for name in REQUIRED:
        if not (ROOT / name).is_file():
            fail(f"missing required file: {name}")

    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    required_manifest = {"name", "version", "minAppVersion", "author"}
    missing = sorted(required_manifest - manifest.keys())
    if missing:
        fail(f"manifest.json is missing: {', '.join(missing)}")

    if manifest["name"] != "Neon Forge":
        fail("manifest theme name must be exactly 'Neon Forge'")

    semver = re.compile(r"^\d+\.\d+\.\d+$")
    for field in ("version", "minAppVersion"):
        if not semver.match(str(manifest[field])):
            fail(f"manifest field {field} is not semantic version x.y.z")

    if "theme" in manifest["name"].lower().split():
        fail("theme name must not contain the standalone word 'Theme'")

    css = (ROOT / "theme.css").read_text(encoding="utf-8")
    if "JetBrains Mono" not in css or "monospace" not in css:
        fail("theme.css must keep JetBrains Mono and monospace fallback declarations")
    if "url(http://" in css or "url(https://" in css:
        fail("theme.css must not load remote assets")

    width, height = png_dimensions(ROOT / "screenshot.png")
    if (width, height) != (512, 288):
        fail(f"screenshot.png must be 512x288; found {width}x{height}")

    versions_path = ROOT / "versions.json"
    if versions_path.is_file():
        versions = json.loads(versions_path.read_text(encoding="utf-8"))
        if manifest["version"] not in versions:
            fail("versions.json does not contain the manifest version")

    print("Neon Forge validation passed")
    print(f"Version: {manifest['version']}")
    print(f"Author: {manifest['author']}")
    print(f"Screenshot: {width}x{height}")


if __name__ == "__main__":
    main()
