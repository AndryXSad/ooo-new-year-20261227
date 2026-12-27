"""Write one out-of-office reply for New Year's Day.

Design: the joke is that on January 1 the auto-reply itself is the
only thing that showed up to work, so it is already employee of
the year; the sender returns January 2 to contest the title. One
sentence, genuine auto-reply wording, no stock champagne or
resolution material.
"""

import os

LINE = (
    "I'm out of office for New Year's Day, so this auto-reply is "
    "currently employee of the year \u2014 I'll return January 2 "
    "to contest the title."
)


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main():
    assert 1 <= len(LINE) <= 280
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
