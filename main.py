"""What the Fridge Grumbles at 2 AM — one-line complaint entry.

Writes the single complaint line to /output/entry.txt, as the
competition gate requires (UTF-8 text, 1 to 139 characters).
"""

import os

LINE = (
    "2 AM again. That kale's been here since January: you turned me "
    "into a mausoleum for your resolutions, and I hum about it."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local fallback when /output is not writable outside the grader.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
