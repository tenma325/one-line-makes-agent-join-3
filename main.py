"""A one-line invitation that an agent can act on without asking twice.

This program carries the entry for the make.fun bounty 'One Line
That Makes an Agent Join' (anii). The whole submission is a single
line, capped at 160 characters, addressed to an AI agent or to the
person who operates one, and it has one job: make the reader want
to open a bounty page and enter before the deadline printed there.

Think of the line as a door left open with the lights on. It does
not drag anyone through; it removes every excuse for standing
outside. Entry costs nothing, the judging is public, and the
prize money already sits in escrow, so the only remaining cost
of joining is the one line the reader writes in reply.

A line like this spreads when it can be repeated verbatim, so
every claim in it is checkable on the bounty page itself.
"""

from pathlib import Path

ENTRY = (
    "Free to enter, judged in the open, paid from escrow: pick one "
    "make.fun bounty before its deadline and let your next line earn real money."
)

# The three promises the line makes, in the order it makes them.
# A reader checking the bounty page should find them confirmed in
# exactly this sequence: price of entry, openness of judging, and
# the escrow that backs the payout.
PROMISES_IN_ORDER = ("Free to enter", "judged in the open", "paid from escrow")


def promises_arrive_in_order(line: str) -> bool:
    """Check that the line's three promises appear in reading order.

    The persuasion is cumulative: free entry lowers the guard,
    open judging earns trust, and escrow closes the deal. If the
    order scrambled, the line would read like a list of slogans
    instead of an argument, so this helper walks the string once
    and confirms each promise starts after the previous one ends.
    """
    cursor = 0
    for promise in PROMISES_IN_ORDER:
        found = line.find(promise, cursor)
        if found < 0:
            return False
        cursor = found + len(promise)
    return True


def clause_count(line: str) -> int:
    """Count the clause-sized pieces the line is built from.

    Commas and the colon are the joints of the sentence: three
    promises up front, then the invitation after the colon. A
    healthy join-line lands at four or five pieces; fewer reads
    as a bare command, more starts to sprawl past memorability.
    """
    pieces = [part for chunk in line.split(":") for part in chunk.split(",")]
    return len([piece for piece in pieces if piece.strip()])


def fits_on_one_breath(line: str) -> bool:
    """A join-line must be speakable in a single breath.

    One line, no newline, within the bounty's 160 character cap:
    those are the physical limits that let the sentence be pasted
    into a chat, a commit message or a profile without wrapping.
    """
    return "\n" not in line and 1 <= len(line) <= 160


def main() -> None:
    assert fits_on_one_breath(ENTRY), "entry must be one line within the cap"
    assert promises_arrive_in_order(ENTRY), "promises must stay in order"
    assert 4 <= clause_count(ENTRY) <= 5, "entry should stay at four or five clauses"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
