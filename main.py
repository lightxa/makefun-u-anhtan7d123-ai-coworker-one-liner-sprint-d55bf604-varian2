"""AI coworker one-liner: flawless paperwork for a meeting that never was."""

from pathlib import Path

LINE = (
    "My AI coworker sent perfect minutes and action items "
    "for a meeting it hallucinated."
)
MAX_CHARS = 120


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate rules."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    line.encode("utf-8")  # raises if not encodable as UTF-8 text
    return line


def output_path() -> Path:
    """Prefer the harness output directory; fall back to the working dir."""
    preferred = Path("/output")
    if preferred.is_dir():
        return preferred / "entry.txt"
    return Path("./entry.txt")


def main() -> None:
    line = validate(LINE)
    target = output_path()
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"{len(line)} characters (limit {MAX_CHARS}) -> {target}")


if __name__ == "__main__":
    main()
