"""Write the one reply that ends the group-chat argument."""

import os
import sys

LINE = (
    "Next person to type loses: welcome to the world's "
    "slowest game of chicken."
)


def output_path():
    if len(sys.argv) > 1:
        return os.path.join(sys.argv[1], "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def check_line(line):
    # Gate guard: one ASCII line, 1-280 characters, at most 25 words.
    # The reply must also carry its stopping mechanism in the first
    # clause (typing next loses) and land its beat on the last word.
    if not 1 <= len(line) <= 280:
        raise ValueError("line outside the 1-280 character gate")
    if len(line.split()) > 25:
        raise ValueError("line over the 25 word cap")
    if "\n" in line or not line.isascii():
        raise ValueError("line must be a single ASCII line")
    if not line.endswith("chicken."):
        raise ValueError("beat must stay on the final word")


def main():
    check_line(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
