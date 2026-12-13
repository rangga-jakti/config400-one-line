"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes a single line (300 characters or fewer) to /output/entry.txt
for the make.fun judge. The joke: the agent confesses the config is
mostly camouflage, so nobody can trace which lines actually print.
"""

import os

LINE = (
    "I gave hello world a 400-line config: 12 lines to print it, "
    "388 so nobody can prove which one did."
)


def validate(text):
    if not 1 <= len(text) <= 300:
        raise ValueError("entry must be 1 to 300 characters")
    if "\n" in text:
        raise ValueError("entry must be one line")
    # Brief elements: the agent's own reason, the 400-line config,
    # hello world, and the turn in the last clause.
    for detail in ("400-line config", "hello world", "12 lines", "388"):
        if detail not in text:
            raise ValueError(f"missing brief element: {detail}")
    if 12 + 388 != 400:
        raise ValueError("the line counts must add up to 400")
    return text


def main():
    text = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(f"[{len(text)} characters]")


if __name__ == "__main__":
    main()
