"""The Funniest Lazy One-Liner.

Writes one joke about being lazy to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: UTF-8 text, 1 to 200 characters.
"""

import os

LINE = "I set my alarm for 6am and spent three hours negotiating it down to noon."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
