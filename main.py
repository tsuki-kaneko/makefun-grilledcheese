"""Entry for make.fun: One-Line Recipe for the Perfect Grilled Cheese."""

import os

SENTENCE = (
    "Butter sourdough edge to edge, layer sharp cheddar with a whisper "
    "of mustard, griddle low and slow until deeply golden, then rest "
    "one minute so the pull stays gloriously gooey."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
