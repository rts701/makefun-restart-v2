#!/usr/bin/env python3
"""Write the honest restart popup line to entry.txt for the harness."""

import os
from pathlib import Path

# The joke is the timing, not the update: the popup always knows exactly
# when losing your place would hurt most, and offers no real choice.
POPUP = (
    "Restart required to install an icon you'll never notice — timed "
    "perfectly for your unsaved doc, 47 tabs, and a meeting in 2 "
    "minutes. [Restart Now] [Lie to Me Later]"
)


def drop_entry(folder: Path) -> Path:
    assert 1 <= len(POPUP) <= 199, "line must be 1-199 characters"
    assert POPUP.strip(), "line must not be whitespace only"
    assert "\n" not in POPUP, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(POPUP, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    drop_entry(out)


if __name__ == "__main__":
    main()
