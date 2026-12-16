"""Emit one small, believable glimpse of everyday life in 2030."""

import os
from pathlib import Path


def prediction_for_2030() -> str:
    """A screen-free escape, undone by one very human question."""
    return (
        "In 2030, we'll pay extra for a screen-free hotel room, "
        "then ask reception for the Wi-Fi password before unpacking."
    )


def main() -> None:
    # Honor the runner's output folder, falling back to /output.
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(
        prediction_for_2030() + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
