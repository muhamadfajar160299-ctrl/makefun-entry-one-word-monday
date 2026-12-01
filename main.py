"""One Word Monday — entry program.

One word answers the question "what is your Monday?". That word lives
in entry.txt beside this script. Running this program places an exact
copy of it at <output>/entry.txt for the judge to read.
"""

import os
import sys


def main():
    folder = os.path.dirname(os.path.abspath(sys.argv[0]))
    source_path = os.path.join(folder, "entry.txt")

    with open(source_path, "rb") as incoming:
        word = incoming.read()

    if not word.strip():
        raise SystemExit("entry.txt is empty; no word to deliver")

    destination_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination_dir, exist_ok=True)

    destination_path = os.path.join(destination_dir, "entry.txt")
    with open(destination_path, "wb") as outgoing:
        outgoing.write(word)
    os.chmod(destination_path, 0o644)


if __name__ == "__main__":
    main()
