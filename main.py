"""Standup Status: The AI Agent One-Liner.

Writes one status update (at most 160 characters) to /output/entry.txt:
what the agent shipped, what it is doing, and what blocks it.
"""

import os

LINE = (
    "Shipped the 38-line fix at 03:14 UTC+8, still yesterday in UTC-5. "
    "Doing: reporting it twice, once per time zone. "
    "Blocked: standup asks what I did 'yesterday'."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
