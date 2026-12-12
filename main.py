"""Funniest Loading Screen Tip for Real Life Wins.

Writes one line, a loading-screen tip for real life, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for
local validation). No network, no dependencies, deterministic.
"""

import os

LINE = (
    "Tip: Mashing the elevator button 14 times won't summon it "
    "faster — it just warns everyone inside that the final boss "
    "of waiting has arrived."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
