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

Final line (77 characters, ends with a period, gate is 1-140):
You kicked me onto the floor at 3 a.m., then blamed the cat. There is no cat.
"""

import os

LINE = "You kicked me onto the floor at 3 a.m., then blamed the cat. There is no cat."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert LINE.endswith(".")
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        with open(os.path.join(fallback, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
