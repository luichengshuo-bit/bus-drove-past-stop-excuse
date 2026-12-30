"""Write the bus's one-sentence excuse to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "I saw you waving in my wing mirror, but I'd already rolled past your stop—and I don't do reruns."


def main() -> None:
    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(ENTRY_TEXT, encoding="utf-8")
    except (OSError, PermissionError):
        fallback_path = Path(__file__).resolve().parent / "entry.txt"
        fallback_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
