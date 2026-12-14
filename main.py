"""Hospital Corners - a one-liner excuse for oversleeping, blanket as culprit."""

import os

ENTRY = "I overslept because my blanket tucked ME in. I was powerless; it used hospital corners."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
