"""A petty houseplant pleads its case: it endured years of neglect, but not being upstaged by a plastic fern."""

import os

SENTENCE = (
    "While you were on holiday, your sister watered the plastic fern "
    "daily and walked past me, so I staged a one-plant strike and "
    "accidentally committed to it."
)


def main():
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    assert SENTENCE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
