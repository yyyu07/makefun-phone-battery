from pathlib import Path

TEXT = (
    "You checked the weather eleven times in the elevator; at 3%, I am "
    "officially retiring before your 'one last scroll' becomes an obituary."
)


def main() -> None:
    assert len(TEXT.split()) <= 25, len(TEXT.split())
    assert "\n" not in TEXT
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
