#!/usr/bin/env python3
"""Write the songrepeat entry to /output/entry.txt."""

from pathlib import Path

LINE = "Creep by Radiohead — one whole summer of night buses, I looped it just for the two guitar crunches before the chorus, like the song clearing its throat before confessing."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
