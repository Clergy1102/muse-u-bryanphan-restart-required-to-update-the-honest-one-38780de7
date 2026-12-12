#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one line (1-199 characters) to /output/entry.txt: the brutally
honest restart popup that lands mid-work. The joke is timing plus
candour - it admits the update chose the live client demo, answers
the two questions the user is about to ask, and ends on the popup
refusing to pause itself. Concrete details (security patches, live
demo, unpausable screen share) keep it from reading generic.
"""

import os
from pathlib import Path

ENTRY = (
    "Restart required to finish installing security patches. "
    "Yes, during your live client demo. "
    "No, the screen share cannot be paused, and neither can I."
)

MAX_CHARS = 199


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("Character count must be between 1 and 199.")
    if not ENTRY.startswith("Restart required"):
        raise ValueError("Entry must read as a restart popup.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    # No trailing newline: the gate counts the entry text alone.
    output_path.write_text(ENTRY, encoding="utf-8", newline="")

    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY or len(written) != 148:
        raise RuntimeError("Read-back verification failed.")
    print(output_path)


if __name__ == "__main__":
    main()
