"""Write the empty mug's 3 PM text message to /output/entry.txt.

The mug has been empty since noon and has watched the water bottle
get refilled twice. It is done being polite: one jealous text,
sent like a human would send it, asking for the afternoon refill
it plainly believes it has earned.
"""

import os

TEXT = (
    "u up? \u2014 your mug, empty since noon. You've refilled the water "
    "bottle twice. I held your mornings together. One refill. Please."
)
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def check(text: str) -> None:
    """Fail loudly rather than ship a text the gate would reject."""
    if not text.strip():
        raise ValueError("text is empty")
    if "\n" in text:
        raise ValueError("text must be a single message on one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text is {len(text)} chars, cap is {MAX_CHARS}")


def main() -> None:
    check(TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(f"{TEXT}  [{len(TEXT)} chars]")


if __name__ == "__main__":
    main()
