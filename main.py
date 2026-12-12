"""A dog's one-line Yelp review of living with its owner.

The joke is the nightly routine, pinned to exact times: the owner
promises "one episode" at 11:04, falls asleep on the couch, wakes at
2, and carries the dog to bed as if the dog were the one who nodded
off. The verdict splits the rating the way a reviewer would --
five stars for the blanket, two for the management -- and the dog
renews anyway, which is the thing it keeps coming back for.
"""

import os

RATING = "★★★★☆"
COMPLAINT = (
    "Every night at 11:04 he says 'one episode,' wakes on "
    "the couch at 2, and carries me to bed like I'm the one who fell "
    "asleep."
)
VERDICT = "Five-star blanket, two-star management; renewing anyway."
REVIEW = f"{RATING} {COMPLAINT} {VERDICT}"


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
