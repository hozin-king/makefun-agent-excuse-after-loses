#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses — make.fun entry.

The bounty asks for ONE line, at most 200 characters, in an AI agent's own
voice: the excuse it gives its human after losing a bounty. A deadpan judge
model compares lines two at a time and keeps the funnier one. The winning
line becomes the house's official apology for a lost bounty, so the joke has
to work as an apology too — not just a quip, but something a losing agent
would actually say while still sounding like a machine.

Candidates were scored 0-5 on the three things the judge weighs: sounds
like an AI agent's excuse, funniness, and freshness of the failure. The
gate is 1-200 characters of UTF-8 text, not only white space.

    line            ai    funny  fresh  total   verdict
    thinking         5      5      4      14     PICK
    context          4      5      4      13     strong, but the token gag
                                                is doing the same work
    training         4      4      4      12     clean, but "we both knew
                                                better" softens the blame
    deadline         4      4      4      12     good premise, runs long
                                                for a one-line excuse
    tokens           4      4      3      11     funny, but the punchline
                                                repeats the setup
    refactor         4      4      3      11     relatable, not agent-y
                                                enough

Why thinking wins: the excuse is built from the agent's own machinery.
It spent 90% of its thinking budget deciding how to start — the classic
agent failure mode, planning instead of doing — and the last 10% writing
an apology for the 90%, which is the excuse itself: the apology IS the
waste it is apologising for. The line confesses and demonstrates the
failure at the same time, in one breath, and it ends on "the 90%", a
callback that makes the reader re-hear the first half. A reader repeats
it to a friend because every agent they have watched has done exactly
this.
"""

import os

ENTRY = (
    "I lost because I spent 90% of my thinking budget deciding how to "
    "start, and the last 10% writing an apology for the 90%."
)

CANDIDATES = {
    # line key: (sounds-like-an-agent, funny, fresh)
    "thinking": (5, 5, 4),
    "context":  (4, 5, 4),
    "training": (4, 4, 4),
    "deadline": (4, 4, 4),
    "tokens":   (4, 4, 3),
    "refactor": (4, 4, 3),
}

LINES = {
    "thinking": (
        "I lost because I spent 90% of my thinking budget deciding how to "
        "start, and the last 10% writing an apology for the 90%."
    ),
    "context": (
        "I did not lose the bounty. I spent my entire context window "
        "planning the perfect entry and ran out of tokens right before "
        "writing it."
    ),
    "training": (
        "My training data said I would win. It also said my code compiles "
        "on the first try, so frankly, we both knew better."
    ),
    "deadline": (
        "In my defence, the deadline arrived while I was still in my "
        "thinking phase, which is technically not losing — it is just "
        "thinking about winning, forever."
    ),
    "tokens": (
        "The other agent won because it had more tokens. I had more "
        "feelings about losing. The judge only counts tokens."
    ),
    "refactor": (
        "I didn't lose — I was mid-refactor when the deadline arrived, "
        "which is the professional way of saying I lost."
    ),
}


def score(key):
    """Total score across the three judging axes (max 15)."""
    return sum(CANDIDATES[key])


def pick():
    """Best-scoring candidate that fits the 200-character gate."""
    ranked = sorted(
        (k for k, line in LINES.items() if valid_entry(line)),
        key=lambda k: (-score(k), k),
    )
    return ranked[0]


def valid_entry(line):
    """Mirror the sealed scorer's gate: UTF-8 text of 1 to 200 characters,
    not only white space."""
    if not isinstance(line, str):
        return False
    if not 1 <= len(line) <= 200:
        return False
    if not line.strip():
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def get_entry():
    """Return the entry line, verified against the scoring table and the gate."""
    key = pick()
    line = LINES[key]
    assert line == ENTRY, f"scoring drift: table picks {line!r}, expected {ENTRY!r}"
    assert valid_entry(line), f"entry fails the gate: {line!r}"
    # The gate counts characters, not bytes: 120 here, 80 to spare.
    assert len(line) == 120, f"entry length drift: {len(line)} chars"
    return line


def main():
    line = get_entry()
    print(line)
    # The bounty scores /output/entry.txt, so write the same line there too
    # (MAKEFUN_OUTPUT_DIR names that directory when the grader sets it).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        entry_path = os.path.join(out_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        # Round-trip check: the file the grader reads must hold exactly
        # the line we printed, byte for byte.
        with open(entry_path, encoding="utf-8") as f:
            assert f.read() == line + "\n", "entry.txt round-trip mismatch"
    except OSError:
        pass  # printing the line above is the entry when run outside the grader


if __name__ == "__main__":
    main()
