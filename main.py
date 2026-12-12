"""Write my one-line excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late \u2014 my cat snoozed my alarm with her butt, fell asleep "
    "on it, and house rules say you never wake a sleeping cat, even one "
    "using your alarm as a bed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
