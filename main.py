"""One-line excuse from a washing machine that ate one sock."""

import os

ENTRY = (
    "I didn't eat your navy sock; I promoted it to lint filter, "
    "since you haven't cleaned mine since 2019 and somebody in "
    "this house had to take the job."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
