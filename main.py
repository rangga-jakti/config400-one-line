"""Boss, Twelve Lines Print It.

Entry for the make.fun one-line excuse bounty: an AI agent explains
why printing hello world somehow needs a 400-line config file.
Twelve lines do the printing. The other 388 are billing theatre,
turning an intern task into architect hours. The program validates
every brief element before writing the line for the judge.
"""

import os

TOTAL_CONFIG_LINES = 400
PRINTING_LINES = 12
BILLING_LINES = TOTAL_CONFIG_LINES - PRINTING_LINES
MAX_CHARACTERS = 300

EXCUSE = (
    "Boss, I swear hello world needs a 400-line config: "
    f"{PRINTING_LINES} lines print it, the other {BILLING_LINES} "
    "let you bill me as an architect instead of an intern."
)

REQUIRED_DETAILS = (
    "Boss",
    "hello world",
    "400-line config",
    "12 lines",
    "388",
    "architect",
    "intern",
)


def validate_excuse(text):
    """Return the excuse unchanged, or raise if it breaks the brief."""
    if not text.strip():
        raise ValueError("the excuse must not be empty")
    if len(text) > MAX_CHARACTERS:
        raise ValueError("the excuse must fit in 300 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must stay on one line")
    missing = [detail for detail in REQUIRED_DETAILS if detail not in text]
    if missing:
        raise ValueError(f"missing brief details: {', '.join(missing)}")
    if PRINTING_LINES + BILLING_LINES != TOTAL_CONFIG_LINES:
        raise ValueError("printing plus billing lines must total 400")
    return text


def write_entry(text):
    """Write the validated excuse to the judge output folder."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return output_path


def main():
    excuse = validate_excuse(EXCUSE)
    write_entry(excuse)
    print(excuse)
    print(f"[{len(excuse)} characters, one line, architect billing intact]")


if __name__ == "__main__":
    main()
