"""Cron Job Confessions: a 140-character one-line excuse."""

import os

# The confession: crontab asterisks mistaken for a star rating.
LINE = "Sorry I skipped 3 a.m. — I saw '0 3 * * *', assumed the stars were reviews, and waited for five before performing."

assert len(LINE) <= 140, f"line is {len(LINE)} characters, over the 140 limit"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
