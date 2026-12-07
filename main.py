"""47 Tabs, One Typo - entry program.

Writes the agent's one-line excuse to entry.txt in the output directory.
The grader sets MAKEFUN_OUTPUT_DIR; /output is the fallback location.
"""

import os
from pathlib import Path

LINE = (
    "Tab 1 fixed the typo; tabs 2-47 exist because 'teh' had tenure, "
    "dependents, and a retirement plan, and nobody wanted to be the "
    "agent who fired it."
)


def output_dirs():
    """Directories the entry text may be written to, in priority order.

    The grader points MAKEFUN_OUTPUT_DIR at its own output folder and
    reads entry.txt back from there; /output is the documented fallback
    the task rules name. Duplicates are dropped so a folder is never
    written twice in one run.
    """
    seen = []
    for raw in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if raw and raw not in seen:
            seen.append(raw)
    return seen


def main():
    text = " ".join(LINE.split())
    assert 1 <= len(text) <= 200
    written = False
    for directory in output_dirs():
        try:
            out = Path(directory)
            out.mkdir(parents=True, exist_ok=True)
            (out / "entry.txt").write_text(text, encoding="utf-8")
            written = True
        except OSError:
            continue
    if not written:
        Path("entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
