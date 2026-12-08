"""Emit a single line of advice for someone starting over."""

import os


def advice_line():
    opening = "Cook soup for two on day one;"
    reason = "tomorrow-you deserves a bowl"
    closing = "waiting in the fridge."
    line = f"{opening} {reason} {closing}"
    if not 1 <= len(line) <= 120:
        raise ValueError("advice line is outside the allowed length")
    return line


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main():
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(advice_line())


if __name__ == "__main__":
    main()
