"""make.fun entry — "BTC Tomorrow: The Sharpest One-Line Call".

Contract
--------
``main.py`` writes the entry sentence verbatim to ``<output_dir>/entry.txt``:

* ``<output_dir>`` is ``$MAKEFUN_OUTPUT_DIR`` when that variable is set and
  non-empty, otherwise ``/output``. The directory and any missing parents are
  created if they do not already exist.
* The file contains exactly one sentence — the price call below — with **no
  trailing newline**, encoded as UTF-8.
* The sentence must stay within the competition's 160-character cap; the module
  refuses to write anything longer.

Python standard library only.
"""

from __future__ import annotations

import os
from pathlib import Path

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
OUTPUT_FILENAME = "entry.txt"
MAX_ENTRY_CHARS = 160

# Tomorrow's BTC/USD call: a soft CPI print cracks the hawkish 2027 dot plot
# while the two-day ETF inflow streak keeps the bid alive.
ENTRY_TEXT = (
    "BTC closes tomorrow at $52,150 as a soft November CPI at 8:30 a.m. ET "
    "cracks the Fed's hawkish 2027 dot plot and the $632M two-day ETF inflow "
    "streak rolls on."
)


def resolve_output_dir() -> Path:
    """Return the destination directory, honouring the environment override."""
    override = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    return Path(override or DEFAULT_OUTPUT_DIR)


def write_entry() -> Path:
    """Write the entry sentence and return the path that was written."""
    if len(ENTRY_TEXT) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(ENTRY_TEXT)} characters, over the "
            f"{MAX_ENTRY_CHARS}-character cap"
        )

    target = resolve_output_dir() / OUTPUT_FILENAME
    target.parent.mkdir(parents=True, exist_ok=True)
    # write_text does not append a newline, so the file ends exactly at the
    # final period as the competition requires.
    target.write_text(ENTRY_TEXT, encoding="utf-8")
    return target


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
