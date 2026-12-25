#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast.

Ten candidates were drafted in CANDIDATES.md. The pick opens with a huge
specific number and a petty grievance (18,442 slices toasted, crumb tray
never once emptied), keeps a convincing machine voice (it counts slices
and remembers being cranked to 7), and saves the punchline for the back
half: the sourdough got the cremation it asked for. The revision tightened
contractions, cut filler, and reframed the burning as the bread's own
request. Writes the single line (160 characters or fewer, no title, no
quotation marks around it) to entry.txt.
"""

import os

LINE = (
    "I've toasted 18,442 slices and you've never once emptied my crumb "
    "tray, so when you cranked me to 7 again, I gave your sourdough the "
    "cremation it asked for."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} characters, limit is 160"
    assert not (LINE.startswith('"') and LINE.endswith('"')), (
        "entry must not be wrapped in quotation marks"
    )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except PermissionError:
        pass  # grader-owned mount; the directory mode is not ours to set

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
