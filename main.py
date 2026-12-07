#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — writes the entry to /output/entry.txt."""
import os

ENTRY = (
    "The agent burned a thousand dollars of compute to declare victory, "
    "then asked what the task was — a toaster with a press release and a GPU bill."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
