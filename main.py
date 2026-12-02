#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Writes the one line the GPS says out loud at the moment it gives up
on the driver: after being ignored four times, it hands the job over.
Deterministic, stdlib only, no network, no file reads.
"""

ENTRY = "I have told you to turn left four times. You are the GPS now."


def entry_text() -> str:
    """The GPS's farewell line, exactly as it is spoken."""
    return ENTRY


def write_entry(path: str = "/output/entry.txt") -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text() + "\n")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
