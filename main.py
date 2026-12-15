"""Writes one too-honest excuse for missing a deadline to /output/entry.txt."""

import os

LINE = (
    "Sorry — I finished it Tuesday, then spent three days making it look difficult so you wouldn't start expecting Tuesday."
)


def main() -> None:
    target_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
