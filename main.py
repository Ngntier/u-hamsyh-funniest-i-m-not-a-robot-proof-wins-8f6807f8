"""Emit a one-sentence proof of an embarrassingly human phone call."""

import os


# The rehearsal-to-panic-to-fake-signal pipeline is the tell.
ENTRY = (
    "I rehearsed my dentist phone call three times, panicked when a human "
    "answered, hung up, and blamed the imaginary bad signal."
)


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main():
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
