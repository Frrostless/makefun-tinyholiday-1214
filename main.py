"""Print one tiny invented holiday and how to celebrate it."""

import os

# Version 4: mismatched gloves.
LINE = (
    "Lost Glove Memorial: wear two mismatched gloves all day in "
    "honor of every glove that never came home."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
