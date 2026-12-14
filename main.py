"""Write one single-sentence late excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late — I only waved at my neighbour, and somehow "
    "ended up holding a ladder, a baby, and a wedding speech."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(EXCUSE) <= 160 and EXCUSE.strip()
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
