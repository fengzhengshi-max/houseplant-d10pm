"""Write the houseplant's note to /output/entry.txt."""

import os

ENTRY = "No need to apologize \u2014 my leaves have simply learned to droop on your schedule."


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
