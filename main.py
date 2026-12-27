"""Write one out-of-office reply for New Year's Day to /output/entry.txt."""

import os

# The new year as a new hire on its first day: cut every wasted
# setup word so the printer detail lands before the scroll.
LINE = (
    "Out for New Year's Day while the new year is still onboarding; "
    "I'll reply January 2nd once it gets a laptop and stops asking "
    "where the printer is."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
