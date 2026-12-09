import os

LINE = '"Wait, I thought this was the free pizza meeting, not the meeting where they fire me in front of everyone."'


def write_entry(line: str) -> str:
    """Return the entry as one clean line."""
    # Collapse any extra whitespace so the line stays a single clean line.
    # Free pizza was the hope; getting fired in front of everyone was the reality.
    # Said out loud, regretted instantly, remembered forever.
    cleaned = " ".join(line.split())
    if not 1 <= len(cleaned) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(cleaned)}")
    return cleaned


def main() -> None:
    entry = write_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
