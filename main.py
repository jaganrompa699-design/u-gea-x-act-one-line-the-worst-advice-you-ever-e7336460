"""The Worst Advice I Ever Followed — make.fun entry.

Writes one confessional line (at most 140 characters): the worst
advice actually followed, and what it cost, to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

LINE = (
    "\"Text her again — she probably missed the first nine.\" "
    "She hadn't. Neither had her dad, whose number it was."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
