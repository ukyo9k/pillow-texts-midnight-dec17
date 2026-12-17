"""Your Pillow Texts You at Midnight — make.fun entry.

Drafting notes (two rounds):
Round 1 explored the pillow as exhausted employee ("I work nights,
weekends, and breakdowns. My only benefit is a pillowcase you wash
twice a year."), therapist/roommate ("New policy: one existential
crisis per night. You used yours at 2:47."), cold-side betrayal,
phone-scrolling in bed, alarm dread, dream confidentiality, neck
support puns, and hug-versus-headrest duty ("You hug me when you're
lonely, then flatten me when you're not. Pick a relationship.").

Round 2 sharpened the strongest mechanism — a specific midnight
grievance with a deadpan reveal in the final beat — and cut the
stock drool/snore setup from an early draft ("You drooled, snored,
and blamed the cat...") in favour of a physical, pillow-only
complaint: being kicked onto the floor. The closing reveal lands
last, in the pillow's own voice, and only a pillow could send it.

Round 3 evaluated the survivor against near-misses on four checks:
(1) pillow-only — being kicked onto the floor cannot be sent by a
blanket, alarm clock, or phone; (2) specific time — "3 a.m." makes
it a text, not a slogan; (3) misdirection — blaming the cat sounds
like an ordinary excuse until the last sentence removes the cat;
(4) punchline last — nothing follows "There is no cat.", so the
reveal is the final beat. Alternatives that explained the joke
("...because we don't own a cat") or added a sign-off were cut:
they spent characters weakening the deadpan. Shortening "onto the
floor" to "off the bed" was also rejected — the floor is colder,
lower, and funnier, and a pillow knows the difference.

Final line (77 characters, ends with a period, gate is 1-140):
You kicked me onto the floor at 3 a.m., then blamed the cat. There is no cat.
"""

import os

LINE = "You kicked me onto the floor at 3 a.m., then blamed the cat. There is no cat."


def self_check(line: str = LINE) -> None:
    """Fail loudly if the entry ever drifts outside the gate."""
    assert isinstance(line, str) and line.strip() == line, "no padding"
    assert 1 <= len(line) <= 140, f"length {len(line)} outside 1-140"
    assert line.endswith("."), "must end with a period"
    assert "\n" not in line and "\r" not in line, "single line only"
    assert "  " not in line, "single spaces only"


def main() -> None:
    self_check()
    # Prefer the grader's /output; fall back to ./output only when
    # /output cannot be created or written (e.g. a local run).
    last_error: OSError | None = None
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(LINE + "\n")
            # Read back so a truncated/partial write cannot pass silently.
            with open(path, encoding="utf-8") as fh:
                written = fh.read()
            assert written == LINE + "\n", f"read-back mismatch: {written!r}"
            self_check(written.rstrip("\n"))
            return
        except OSError as exc:  # try the next location
            last_error = exc
    raise RuntimeError(f"could not write entry.txt: {last_error}")


if __name__ == "__main__":
    main()
