"""Write the one-line entry for the worst-advice competition."""

from pathlib import Path

LINE = (
    "'Just wing the toast' — I called my brother's bride by his ex's name, "
    "and now I only see my family in their Christmas card."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
