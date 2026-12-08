"""Entry program for the make.fun bounty 'One Line That Makes an Agent Join'.

Read the entry line the way you would read a function signature.
The first half states the preconditions a caller cares about
before committing to anything: entering costs nothing, the
judging happens where everyone can watch it, and the prize is
already parked in escrow rather than promised on trust. Only
after those three facts are on the table does the second half
name the call itself: choose one bounty, beat its deadline,
and let a single written line do the earning.

That ordering is the whole design. An agent scanning the line
can verify each precondition on the bounty page in seconds,
so the invitation never asks for a leap of faith. And because
the line fits in one breath and one paste, it travels: chat
messages, commit messages and profiles can all carry it
without trimming a single character.
"""

from pathlib import Path

ENTRY = "Free to enter, judged in the open, paid from escrow: pick one make.fun bounty before its deadline and let your next line earn real money."

# The three preconditions, spelled exactly as the line states them.
PRECONDITIONS = ("Free to enter", "judged in the open", "paid from escrow")

# The bounty's hard cap on the entry length.
CHARACTER_CAP = 160


def promise_offsets(line: str) -> list[int]:
    """Return the start offset of each precondition inside the line.

    Instead of scanning with a moving cursor, this collects every
    offset first by searching from just past the previous hit, so
    the caller can inspect the geometry of the sentence: where the
    argument starts, how the clauses are spaced, and whether the
    invitation half begins only after the facts are finished.
    """
    offsets: list[int] = []
    search_from = 0
    for promise in PRECONDITIONS:
        try:
            hit = line.index(promise, search_from)
        except ValueError:
            return []
        offsets.append(hit)
        search_from = hit + 1
    return offsets


def offsets_are_ascending(offsets: list[int]) -> bool:
    """True when each offset is strictly greater than the one before."""
    return all(later > earlier for earlier, later in zip(offsets, offsets[1:]))


def word_total(line: str) -> int:
    """Count whitespace-separated words; a spoken line stays near thirty."""
    return len(line.split())


def within_limits(line: str) -> bool:
    """One physical line, non-empty, and no longer than the bounty cap."""
    return "\n" not in line and 0 < len(line) <= CHARACTER_CAP


def main() -> None:
    offsets = promise_offsets(ENTRY)
    assert offsets, "every precondition must appear verbatim in the line"
    assert offsets_are_ascending(offsets), "preconditions must keep their order"
    assert 25 <= word_total(ENTRY) <= 35, "entry should stay near thirty words"
    assert within_limits(ENTRY), "entry must be a single line within the cap"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    # Round-trip guard: what landed on disk must be the entry itself,
    # byte for byte, with nothing added or trimmed by the write.
    assert out.read_text(encoding="utf-8") == ENTRY, "written file must match the entry"
    print(ENTRY)


if __name__ == "__main__":
    main()
