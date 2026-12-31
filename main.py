"""Write the bus's one-sentence excuse for driving past the stop."""

from pathlib import Path

SENTENCE = (
    "Sorry — I saw you waving, but the woman in the third row had just "
    "pulled the cord for the next stop while balancing a leaking soup "
    "container on her knees, and I panicked and chose the soup."
)


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
