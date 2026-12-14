"""Print one tiny invented holiday and how to celebrate it."""

import os

# Version 1 (champion): dessert first, sun's fault.
LINE = (
    "Early Dark Feast: eat dessert before dinner because the sun set "
    "at four and rules are clearly negotiable."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
