"""What You'd Do With Your Last $100 — make.fun entry.

Bounty: u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574
Task: one line, at most 280 characters, saying exactly what the entrant
would spend their last $100 on and why.

The line is concrete down to the dollar: an $89 winter coat plus $11 of
tea adds up to exactly $100, and the reason is a confession — mum once
spent her last hundred on me and never mentioned it. No vague intention,
no jargon, one read. The coat is the buy, the tea is the last $11, and
the confession is the part that sticks after the read.

The program writes that line, deterministically, to /output/entry.txt.
"""

import os

ENTRY_LINE = (
    "I'd buy my mum the $89 winter coat she's pointed at in the market "
    "window for two winters running, and spend the last $11 on her "
    "favourite tea — because she once spent her last hundred on me and "
    "never once mentioned it."
)


def main():
    # Guard the gate the sealed scorer enforces: 1 to 280 characters,
    # one line, not only whitespace.
    assert 1 <= len(ENTRY_LINE) <= 280, "entry line outside 1-280 chars"
    assert "\n" not in ENTRY_LINE.strip(), "entry line must be a single line"
    assert ENTRY_LINE.strip(), "entry line must not be blank"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
