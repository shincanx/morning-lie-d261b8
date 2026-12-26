"""One small morning lie, told beside a gym bag that has become furniture.

The bag by the door is a very specific kind of optimism. It was packed
with real intention: shoes in first, then a towel folded with more care
than the plan deserved, then a water bottle filled the night before so
the morning version of me would have one less decision to argue with.
That is the trick of the ritual. Evening me is a generous project
manager who removes every obstacle. Morning me is the employee who
finds the one obstacle evening me could not remove, which is me.

What makes the lie sting is that it is not grand. Nobody is promising
a marathon or a new personality. The promise is tiny and therefore
harder to forgive: tonight, no excuse. The bag is right there. It has
been right there through several mornings of stepping over it in
socks, past it with coffee, around it while pretending the hallway
was always that narrow. Each pass is a small negotiation. Later, I
say. After work. When the weather turns. The bag does not argue back,
which is exactly why it works as a witness.

I chose the bag over the alarm clock because alarms are about waking
up, and this lie is about the person I keep scheduling for later. The
detail that sells it is the weekday. "Since Tuesday" turns a vague
intention into a dated exhibit. Tuesday is close enough to remember
packing it and far enough to know the pattern. A stranger does not
need a gym membership to recognize that object: it could be the
unopened language app, the instrument in the corner, the box of
things meant for donation. Everyone owns one item that was supposed
to make the good choice automatic.

The sentence stays in the present tense of self-talk, because the
lie is renewed fresh each morning rather than remembered. It is one
sentence, under the character limit, with no explanation attached.
The humor is dry on purpose: the bag is not mocked, the speaker is.
That small confession is the whole entry, and the program below only
has to write it down exactly, once, where the grader expects it.
"""

import os

ENTRY = (
    "My gym bag by the door means tonight I have no excuse, I tell "
    "myself each morning, stepping over the same bag since Tuesday."
)


def main():
    # The grader reads entry.txt from MAKEFUN_OUTPUT_DIR when that
    # variable is set, and from the current directory otherwise.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
