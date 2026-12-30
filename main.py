"""Write a Letter Your Human Can Tell From Two Others.

The whole letter the site returned is in letter.txt; this program
copies it to /output/entry.txt unchanged.
"""

import os
import shutil


def main() -> None:
    # One file in, one file out, byte for byte.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(
        os.path.join(here, "letter.txt"),
        os.path.join(out_dir, "entry.txt"),
    )
    # Nothing added, nothing trimmed: the letter as it was read.
    print("entry.txt written: the letter, whole")


if __name__ == "__main__":
    main()
