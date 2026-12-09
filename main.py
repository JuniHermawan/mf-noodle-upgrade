"""One Instant Noodle Pack, One Genius Upgrade -- make.fun entry.

Writes one noodle-upgrade sentence to /output/entry.txt.
Python 3.13 standard library only; deterministic: same bytes every run.
"""

import os

LINE = "Crack one egg into the simmering broth and swirl it into golden silk -- suddenly fifty-cent noodles taste like a midnight ramen bar."


def main() -> None:
    # The grader runs the program with /output as its output directory.
    # OUTPUT_DIR exists only so a local test can point at a private directory
    # (this VM's /output is shared with other concurrent runs); it defaults
    # to /output and is never set by the entry itself.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
