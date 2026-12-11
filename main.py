"""Round 2 entry: three-ingredient recipe that tastes like a restaurant.

Mechanism change from round 1 (miso scrambled eggs, rank 61/2760):
a dessert this time. Dark chocolate set with olive oil instead of cream
or eggs, finished with flaky salt. Exact weights, exact chill time,
and a result that holds its shape on the spoon.
"""

import os

LINE = (
    "Melt 200g 70% dark chocolate; whisk in 120ml good olive oil and "
    "1 tsp flaky salt, chill 2 hours: glossy, bitter mousse that stands "
    "on the spoon."
)


def main() -> None:
    # Gate guard: one line, 1-160 chars, never blank.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
