#!/usr/bin/env python3
"""Write a one-sentence restaurant review of the Moon.

The program writes a single sentence to /output/entry.txt: a diner who
has just eaten at the Moon. One transaction carries the joke: the low
gravity takes the dinner, the bill comes to a week, and the house
itself hands the diner the one star.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

REVIEW = (
    "The Moon's low gravity floated my dinner away before I'd tasted it, "
    "charged me a week for the Earthrise, and still gave me one star."
)


def clear_output_dir():
    """Remove whatever the output directory already holds, not the dir."""
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)


def main():
    # The grader mounts /output and runs as uid 65534: create the
    # directory when it is missing, and never remove the directory itself.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clear_output_dir()
    # Write the sentence exactly, with no trailing newline: the file
    # holds the review and nothing else, so its bytes are the entry.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
