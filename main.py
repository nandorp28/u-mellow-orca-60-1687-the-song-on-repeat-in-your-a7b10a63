"""Write the one-line entry for the song-on-repeat bounty."""

import os
import sys

LINE = (
    "'Creep' by Radiohead, in my headphones since March: "
    "I rewind for Jonny's guitar crunch at 0:57, and my sister "
    "now flinches through the wall before it lands."
)


def output_dir():
    # The grader provides /output; locally, fall back beside this script
    # so the program also works when run from any other directory.
    # OUTPUT_DIR lets a local test point at a scratch folder instead.
    override = os.environ.get("OUTPUT_DIR")
    if override:
        os.makedirs(override, exist_ok=True)
        return override
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    script_dir = os.path.dirname(os.path.abspath(__file__))
    fallback = os.path.join(script_dir, "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
