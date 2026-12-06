#!/usr/bin/env python3
"""Render the command icons in art/icons/*.svg to 1.7/Textures/UI/Commands/HighDensityAnimals/.

    pip install resvg-py
    python tools/build_textures.py

The SVGs are hand-written at 128 x 128 in the vanilla command-icon style: flat
fills, black outlines, no drop shadow. Edit them directly and re-run this script.
"""
import os

import resvg_py

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICON_SRC = os.path.join(REPO, "art", "icons")
ICON_OUT = os.path.join(REPO, "1.7", "Textures", "UI", "Commands", "HighDensityAnimals")


def main():
    os.makedirs(ICON_OUT, exist_ok=True)
    count = 0
    for filename in sorted(os.listdir(ICON_SRC)):
        if not filename.endswith(".svg"):
            continue
        with open(os.path.join(ICON_SRC, filename), encoding="utf-8") as handle:
            png = bytes(resvg_py.svg_to_bytes(svg_string=handle.read()))
        with open(os.path.join(ICON_OUT, filename[:-4] + ".png"), "wb") as handle:
            handle.write(png)
        count += 1
    print(f"Rendered {count} icons into {ICON_OUT}")


if __name__ == "__main__":
    main()
