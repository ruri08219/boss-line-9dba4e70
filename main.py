"""One line to your boss you'd never send, for make.fun.

Writes the single entry line to /output/entry.txt.
Gate: /output/entry.txt, UTF-8, 1-200 characters, one line.
"""

import os

LINE = (
    "Love that the 7 a.m. meeting was 'optional' — bold of you "
    "to cite my absence in my review for believing you."
)


def main() -> None:
    # Gate guard: one line, 1-200 characters, no newline.
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
