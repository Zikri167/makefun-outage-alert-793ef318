"""Write a three-word production outage alert to /output/entry.txt."""

import os

ALERT = "Pager Missed You (it escalates to my mom now)"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ALERT + "\n")


if __name__ == "__main__":
    main()
