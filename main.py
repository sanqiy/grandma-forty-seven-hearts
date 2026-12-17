"""Grandma's text: forty-seven hearts, one zoom attempt."""
import os

LINE = (
    "Honey, I tapped the heart on your photo 47 times trying to zoom in. "
    "Anyway, I'm your biggest fan now. It is official."
)


def main():
    assert len(LINE) <= 120, len(LINE)
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
