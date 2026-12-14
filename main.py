"""Print one tiny invented holiday and how to celebrate it."""

import os

# Version 2: the kitchen bow.
LINE = (
    "Almost Done Day: finish the smallest unfinished thing in the "
    "house and take a bow in the kitchen."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
