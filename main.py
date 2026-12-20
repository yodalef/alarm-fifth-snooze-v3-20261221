"""Emit one alarm-clock text, called like a ringside upset."""

import os
from pathlib import Path

# The clock has stopped pleading and started doing play-by-play.
COMMENTARY = (
    "Live from the nightstand, folks: fifth snooze, and he remains undefeated "
    "under the duvet as his 9 a.m. meeting starts without him!"
)
CHARACTER_CEILING = 139


def deliver() -> None:
    if not 1 <= len(COMMENTARY) <= CHARACTER_CEILING:
        raise ValueError(f"entry length {len(COMMENTARY)} is outside the gate")

    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(COMMENTARY, encoding="utf-8")
    print(len(COMMENTARY))


if __name__ == "__main__":
    deliver()
