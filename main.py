"""Write the lazy one-liner to the competition output file."""

from pathlib import Path

LINE = (
    "My fitness tracker congratulated me for standing, "
    "so I sat back down to celebrate properly."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
