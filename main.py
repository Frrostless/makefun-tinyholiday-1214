"""Print one tiny invented holiday and how to celebrate it."""

import os

# Version 3: November, answered warmly.
LINE = (
    "Reply to the Old Text Day: answer one message from November "
    "with warmth and no explanation."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
