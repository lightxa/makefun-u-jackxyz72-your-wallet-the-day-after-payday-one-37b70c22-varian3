"""One honest wallet line for the day after payday (variant 3)."""

from pathlib import Path

# The amounts are deliberate: 1450 + 612 + 386 + 319.80 + 75 = 2842.80,
# so a $2,847 payday leaves exactly $4.20. The arithmetic is the joke's spine.
LINE = (
    "Yesterday I held $2,847; today $1,450 rent, a $612 student loan, "
    "$386 Firestone brakes, $319.80 groceries, and Maya's $75 wedding "
    "envelope left me exactly $4.20 for the bus home."
)


def validate(text: str) -> bool:
    """Return True only if the text passes the one line, 200 char gate."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= 200:
        return False
    if text.strip() != text or not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main() -> None:
    if not validate(LINE):
        raise ValueError(f"entry failed gate validation: {len(LINE)} chars")

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")

    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
