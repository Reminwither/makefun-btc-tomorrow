"""make.fun entry — "BTC Tomorrow: The Sharpest One-Line Call".

Contract
--------
``main.py`` writes the entry sentence verbatim to ``<output_dir>/entry.txt``:

* ``<output_dir>`` is ``$MAKEFUN_OUTPUT_DIR`` when that variable is set and
  non-empty, otherwise ``/output``. The directory and any missing parents are
  created if they do not already exist.
* The file contains exactly one sentence — the price call below — with **no
  trailing newline**, encoded as UTF-8.
* The sentence must stay within the competition's 160-character cap and pass
  :func:`validate_entry` before anything is written.

Python standard library only.
"""

from __future__ import annotations

import os
import re
from pathlib import Path

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
OUTPUT_FILENAME = "entry.txt"
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 160

# The catalyst this call leans on: the scheduled November CPI print.
CATALYST_PHRASE = "soft November CPI at 8:30 a.m. ET"

# Abbreviations whose periods must not be mistaken for sentence breaks.
_ABBREVIATION_RE = re.compile(r"(?:\b(?:[ap]\.m\.|U\.S\.|e\.g\.|i\.e\.))", re.IGNORECASE)

# An exact dollar price carries a thousands separator, e.g. "$52,150".
_EXACT_PRICE_RE = re.compile(r"\$\d{1,3}(?:,\d{3})+(?:\.\d+)?")

# Line E: exact $52,150 (just above the $51,100 high) on one catalyst — the November CPI print — plus the $632M two-day ETF inflow streak; best on price precision, single catalyst, conviction, zero filler.
ENTRY_TEXT = (
    "BTC closes tomorrow at $52,150 as a soft November CPI at 8:30 a.m. ET "
    "cracks the Fed's hawkish 2027 dot plot and the $632M two-day ETF inflow "
    "streak rolls on."
)


def validate_entry(entry: str) -> None:
    """Raise ``ValueError`` unless ``entry`` is a valid one-line price call.

    Checks, in order: no trailing whitespace; a sane length inside the
    competition cap; a single line; exactly one terminal period with no
    internal sentence break (abbreviation periods such as ``a.m.`` excluded);
    an exact dollar price; and the catalyst phrase.
    """
    if not isinstance(entry, str):
        raise TypeError(f"entry must be str, got {type(entry).__name__}")
    if entry != entry.rstrip():
        raise ValueError("entry has trailing whitespace")
    if not MIN_ENTRY_CHARS <= len(entry) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, expected "
            f"{MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.endswith("."):
        raise ValueError("entry must end with a single terminal period")

    # Strip the terminal period, then remove abbreviation periods; any period
    # left over is an internal sentence break.
    body = _ABBREVIATION_RE.sub(" ", entry[:-1])
    if "." in body:
        raise ValueError("entry contains an internal sentence break")
    if "?" in entry or "!" in entry:
        raise ValueError("entry must contain exactly one sentence")

    if not _EXACT_PRICE_RE.search(entry):
        raise ValueError("entry must contain an exact dollar price, e.g. $52,150")
    if CATALYST_PHRASE not in entry:
        raise ValueError(f"entry must name the catalyst phrase: {CATALYST_PHRASE!r}")


def resolve_output_dir() -> Path:
    """Return the destination directory, honouring the environment override."""
    override = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    return Path(override or DEFAULT_OUTPUT_DIR)


def write_entry() -> Path:
    """Validate the entry, then write it and return the path written."""
    validate_entry(ENTRY_TEXT)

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
