"""Write one line of advice for someone starting over."""

from pathlib import Path

ENTRY = "Cook one real meal, call one old friend, and the new life starts to feel like yours."

DESTINATION = Path("/output/entry.txt")


def main() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
