"""Smoke detector restaurant review: write one line to /output/entry.txt."""

import os

LINE = (
    "One star: I screamed for six minutes while Dad called the chicken "
    "'blackened' and flapped a tea towel at me — sir, I didn't set the "
    "garlic bread's hair on fire."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
