"""Where the GPS Finally Gives Up.

Writes the one line a navigation device says out loud at the moment it
stops trying to place you, to /output/entry.txt. Stdlib only.
"""

import os

LINE = (
    "Right. I've asked all twelve satellites, and every one of "
    "them has blocked me. You're on your own. Good luck."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
