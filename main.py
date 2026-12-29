"""Validate and write the entry text to the configured output file."""

from pathlib import Path

MAX_LENGTH = 200
ENTRY = "Your keys locked themselves inside one of the antique glass cases at the locksmith museum, gleaming calmly beneath a brass plaque celebrating the triumph of security over human foresight."
OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(entry: str) -> None:
    if not isinstance(entry, str):
        raise ValueError("ENTRY must be a string")
    if not (1 <= len(entry) <= MAX_LENGTH):
        raise ValueError(f"ENTRY must be between 1 and {MAX_LENGTH} characters")
    if "\n" in entry or "\r" in entry or entry.splitlines() != [entry]:
        raise ValueError("ENTRY must be a single line")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(f"{ENTRY}\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
