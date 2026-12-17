"""Pillow midnight text: writes one line to /output/entry.txt."""

import os

LINE = ("You drooled on me again. I have seen your dreams, and frankly, "
        "the one about teeth needs a professional.")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 140, "the entry must fit the 140-character cap"
    assert line.endswith("."), "the pillow gets the last word, with a period"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
