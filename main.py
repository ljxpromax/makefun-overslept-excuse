"""Write the one-line oversleeping excuse entry for make.fun.

The entry is 103 characters, within the bounty's 120-character limit.
"""

from pathlib import Path

ENTRY = (
    "My alarm went off at 7, so I negotiated a ceasefire "
    "and both sides agreed to pretend it never happened."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
