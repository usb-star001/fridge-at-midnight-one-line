"""One Line: The Fridge at Midnight — entry program.

Writes the entry's single sentence to /output/entry.txt.
The line: a midnight fridge run finds a note that predicted the
exact minute, posture and craving — and the chewing has already
started. Revised after a blind gate kill pass found the first
draft's payoff confirmed instead of twisting.
"""

import os

LINE = (
    "I opened the fridge at midnight and found my note on the last "
    "3 meatballs: '12:07. Sink. Fingers. Napkin on your left.' It "
    "was 12:07, and I was already chewing."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Empty the output directory's contents, never the directory itself:
    # a grader may mount /output under a read-only parent.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
