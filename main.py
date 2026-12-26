"""A petty houseplant pleads its case: it endured years of neglect, but not being upstaged by a plastic fern."""

import os

SENTENCE = (
    "I survived two years of your tap water and that scorching windowsill, "
    "but ten days of your sister watering the plastic fern daily while "
    "ignoring me was where I drew the line."
)


def main():
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    assert SENTENCE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
