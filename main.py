"""Entry for the make.fun 3-ingredient recipe bounty.

Writes one recipe line to entry.txt in $MAKEFUN_OUTPUT_DIR when that
environment variable is set, otherwise to /output/entry.txt.

The line won a 10-candidate tournament scored on specificity, surprise,
and freshness (14/15, ahead of a miso-butter sweet potato and a pea
puree at 13/15). A revision pass added the medium-heat cue and the
glossy-ribbon doneness cue, landing at 157 characters.
"""

import os
from pathlib import Path

LINE = (
    "Whisk 3 eggs with 1 tsp white miso, pour over 30g butter in a cold "
    "nonstick pan, medium heat: stir 30s on, 10s off, 3 min; pull while "
    "glossy custard ribbons."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
