"""Grandma's Funniest One-Liner entry: write one text line to /output/entry.txt."""

from pathlib import Path

LINE = "Dear, I put your photo on the fridge. The Wi-Fi password is under it, so now everyone visits."


def main() -> None:
    # Gate self-check: one line, 1-120 chars incl. newline.
    assert "\n" not in LINE and 1 <= len(LINE) + 1 <= 120 and LINE.strip()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
