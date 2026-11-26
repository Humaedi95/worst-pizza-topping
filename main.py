"""Worst Pizza Topping entry: writes one funny one-liner to /output/entry.txt."""

import os

ENTRY = (
    "Meet the Monday Pizza, topped with soggy cereal and cold coffee grounds "
    "\u2014 it tastes exactly like your alarm clock sounds."
)


def main() -> None:
    line = ENTRY.strip()
    assert line == ENTRY, "entry must not have leading/trailing whitespace"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)}-character entry to {out_path}")


if __name__ == "__main__":
    main()
