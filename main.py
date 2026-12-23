"""The 3 PM text message nobody asked their mug to send.

By mid-afternoon the coffee is gone and all that remains in the mug
is a dried ring and a growing sense of betrayal. This entry imagines
the mug finally picking up a phone: it is 3 PM, it is empty, and it
has demands, plus a threat to trade your afternoon secrets to the
kettle if a refill does not arrive soon. The message had to fit in
a single line of at most 160 characters, and the finished text
comes in at 141, leaving the mug just enough room to sound smug.
Running this program writes that one line, exactly as composed,
to the required output file so the mug's complaint is delivered
on time for the afternoon slump.
"""

from pathlib import Path

ENTRY = (
    "It's 3 PM, I'm your mug, and I'm down to a coffee ring and a grudge "
    "— refill me now or I start telling the kettle all your afternoon secrets."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def measure(text: str) -> int:
    """Return how many characters the mug is spending on this message."""
    return len(text)


def spare_characters(text: str, limit: int = MAX_CHARS) -> int:
    """Return how many characters the mug chose not to spend."""
    return limit - measure(text)


def fits_the_limit(text: str, limit: int = MAX_CHARS) -> bool:
    """Check the message stays a single line inside the character cap."""
    return "\n" not in text and measure(text) <= limit


def deliver_text(text: str = ENTRY, path: Path = OUTPUT_PATH) -> Path:
    """Write the mug's one-line message to the output path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    return path


def main() -> None:
    if not fits_the_limit(ENTRY):
        raise SystemExit("entry breaks the one-line / 160-character rule")
    written = deliver_text()
    print(f"wrote {written} ({measure(ENTRY)} characters, one line)")
    print(f"characters to spare: {spare_characters(ENTRY)}")


if __name__ == "__main__":
    main()
