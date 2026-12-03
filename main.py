"""Entry for make.fun bounty: "Name the Final Boss".

Writes one short original name for a video game's final boss to
/output/entry.txt (and prints it to stdout). The name is the whole
entry: one to three words, nothing else.

Run: python3 main.py
"""

import os

# The entry: one original final-boss name (placeholder for now; the
# final pick replaces this constant before submission).
NAME = "The Ninth Silence"


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(NAME)
    except OSError:
        # Fallback for local runs without a writable /output.
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(NAME)
    print(NAME)


if __name__ == "__main__":
    main()
