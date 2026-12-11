"""One Line: The Moon's Review of Earth — make.fun entry.

Competition: u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e

Writes the Moon's one-line review of Earth to entry.txt inside
$MAKEFUN_OUTPUT_DIR (falling back to /output, then the working
directory). The review lands like a landlord's verdict after four
billion years of tidal service: beautiful lights, loud tenants, lease
renewed anyway. One line, inside the 140-character gate.
"""

from os import environ
from pathlib import Path

ENTRY_PARTS = (
    "Four billion years pulling your tides, and my review is:",
    "beautiful lights, loud tenants — I'd still renew the lease.",
)
ENTRY_TEXT = " ".join(ENTRY_PARTS) + "\n"


def output_dir() -> Path:
    """Resolve where entry.txt should be written."""
    configured = environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def write_entry() -> None:
    folder = output_dir()
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
