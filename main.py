# SPDX-License-Identifier: MIT
"""BTC tomorrow entry: write the judged call to /output/entry.txt."""
from pathlib import Path

ENTRY_TEXT = (
    "BTC reclaims $48,764 tomorrow and closes near $49,400 as BlackRock, "
    "Coinbase and Fidelity backing a post-quantum plan turns quantum "
    "fear into a bid. Dead on an hourly close below $46,150."
)


def write_entry() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
