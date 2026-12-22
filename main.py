"""Write a one-line excuse for forgetting to reply."""

import os
import sys


LINE = (
    "I replied in my head so confidently that my brain marked it sent, "
    "enjoyed the closure, and filed your actual message under 'handled' "
    "like a read receipt with amnesia."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
