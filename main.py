#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — writes the line to /output/entry.txt.

The line is the team-locked final (117/200, 21 words): the battery at 3%
delivers its verdict on a sunset filmed for twelve likes.
"""
import os
from pathlib import Path

LINE = ("3% left, filming this sunset for twelve likes; I'm not dying "
        "for your audience, I'm dying instead of you watching it.")


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    root = Path("/output")
    try:
        root.mkdir(parents=True, exist_ok=True)
        return root
    except OSError:
        return Path("out")


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert "\n" not in LINE
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)}/200 characters, {len(LINE.split())}/25 words")


if __name__ == "__main__":
    main()
