"""Write the router's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I dropped your call because the microwave started gossiping "
    "on my channel. I route packets, not drama."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError("entry line must be 1-160 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
