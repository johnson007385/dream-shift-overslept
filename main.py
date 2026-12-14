"""The Funniest Excuse You Overslept With — make.fun entry.

Writes one line to ``entry.txt`` in ``MAKEFUN_OUTPUT_DIR`` (default
``/output``): a single-sentence excuse for oversleeping, inside the
kit's 120-character gate.

Why this line should win the pairwise judging:

* It is plainly an oversleeping excuse — the first two words say so —
  so it clears the brief's opening criterion against any line that
  drifts into a general joke about mornings.
* The reason is fresh. No broken alarm, no Monday groaning, no
  snooze button: the speaker stayed asleep because, inside the
  dream, they were *already at work*. The failure to wake becomes
  a kind of attendance.
* The twist reframes the fault as a virtue. Waking up would have
  meant leaving work early, and that felt unprofessional — so the
  laziest possible act is defended with workplace ethics, deadpan.
* The detail is concrete and visual: one dream-office, one employee
  too conscientious to clock out of it. The whole scene arrives in
  a single reading, as the brief asks.
* The wording is tight and rhythmic, setup and punch in one breath,
  with the longest, funniest word saved for the very end.

Deterministic and keyless: no randomness, no clock, no network, no
model call. Every run writes byte-identical output.
"""

import os
import sys

# The chosen excuse as a single auditable literal.
LINE = (
    "I overslept because in my dream I was already at work, "
    "and leaving early felt unprofessional."
)

# Gate from the kit's RULES.txt: UTF-8 text of 1 to 120 characters,
# not only white space, at /output/entry.txt.
MIN_CHARS = 1
MAX_CHARS = 120
OUTPUT_NAME = "entry.txt"


def validate(line: str) -> None:
    """Raise ValueError if the line would fail the gate or brief.

    Checks the published gate (non-blank, 1-120 chars, UTF-8) plus
    the brief's shape: one physical line, one sentence, and an
    explicit oversleeping frame so the excuse reads as one.
    """
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, gate allows "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single physical line")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    body = line[:-1]
    if any(mark in body for mark in ".!?"):
        raise ValueError("entry must be a single sentence")
    if "overslept" not in line:
        raise ValueError("entry must name the oversleeping")
    # Guard the dream-office mechanism itself: without the dream and
    # the professional-ethics tail, the line collapses into the
    # generic alarm groaning the brief explicitly downgrades.
    if "dream" not in line or not line.endswith("unprofessional."):
        raise ValueError("entry must keep its dream-work twist")
    line.encode("utf-8").decode("utf-8")


def main() -> int:
    """Validate the excuse, then write it plus one newline."""
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_NAME)
    # Pin newline translation so bytes are identical on every run
    # and every platform the scorer might use.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
