"""One-line Yelp review, written by the dog who lives there."""

import os

REVIEW = (
    "2 stars: He locks me out, showers singing to the tiles, and returns "
    "in the blue towel smelling like a stranger. I rub myself all over "
    "his ankles until he's mine again. Would rebook."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
