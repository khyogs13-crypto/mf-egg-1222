"""One egg, upgraded: a Parmesan frico skirt instead of plain frying oil."""

import os

LINE = (
    "Crack one 50g egg onto 25g grated Parmesan (1:2) in a dry 180°C pan; "
    "cook 2 minutes until a lacy golden frico skirt forms, yolk jammy, "
    "then fold for crisp, salty, molten bites."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 179, f"entry is {len(LINE)} chars, brief allows under 180"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)} chars")


if __name__ == "__main__":
    main()
