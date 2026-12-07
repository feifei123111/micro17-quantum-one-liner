"""Quantum One-Liner Sprint — make.fun micro entry.

The program writes the one-liner to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR (default /output). Pure standard library,
deterministic output, no trailing newline.
"""

import os

ENTRY = "Schrödinger's deploy: the feature is both shipped and rolled back until someone checks the dashboard."
LIMIT = 280


def target_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(path):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


def main():
    assert len(ENTRY) <= LIMIT, f"entry too long: {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    path = target_path()
    write_entry(path)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
