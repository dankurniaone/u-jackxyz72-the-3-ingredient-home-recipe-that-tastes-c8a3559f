#!/usr/bin/env python3
"""3-ingredient home recipe entry: potato pave, pressed overnight."""

import os

LINE = (
    "Slice 800g potatoes 2mm; layer with 100g melted butter, 150ml cream; "
    "bake 160\u00b0C 90 min, press overnight, fry cubes crisp: golden pav\u00e9."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line outside the 1-160 gate"
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
