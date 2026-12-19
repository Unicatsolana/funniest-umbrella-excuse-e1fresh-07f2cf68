"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I'm not lost; I'm in the station lost-property bin, still damp, "
    "waiting for you to describe me as more than 'the black one.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
