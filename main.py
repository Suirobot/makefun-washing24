"""One-line excuse from a washing machine that ate one sock."""

import os

ENTRY = (
    "I kept your navy sock because you overload me every Sunday "
    "and never clean my filter, so I took a small payment."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
