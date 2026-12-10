from pathlib import Path


def load_line() -> str:
    path = Path(__file__).with_name("entry.txt")
    return path.read_text(encoding="utf-8").strip()


def validate(line: str) -> str:
    cleaned = " ".join(line.split())
    if not 1 <= len(cleaned) <= 199:
        raise ValueError(f"line must be 1-199 characters, got {len(cleaned)}")
    if "\n" in line.strip():
        raise ValueError("entry must be exactly one line")
    if len(cleaned.split()) < 8:
        raise ValueError("line is too short to land the joke")
    return cleaned


def render() -> str:
    return validate(load_line())


def main() -> None:
    print(render())


if __name__ == "__main__":
    main()
