"""Writes a seven-day plan for a first $1,000 with an AI agent."""

import os

PLAN = (
    "Days 1-2: your agent lists 100 local plumbers, dentists and salons "
    "with no online booking and drafts a one-line pitch: every missed "
    "call gets an instant text back with a booking link. Days 3-4: it "
    "builds a live demo on a $12 domain - missed-call text-back, review "
    "replies in the owner's voice, a simple booking page - and you walk "
    "into 20 shops showing their own name on it. Price: $250 setup, paid "
    "upfront by card link before anything is switched on, then $79 a "
    "month. Four yeses make $1,000 inside the week. The agent does the "
    "research, outreach drafts, demo, replies and follow-ups; you do the "
    "handshakes. Start cost stays under $30 for the domain and a texting "
    "number, with no ads and no inventory, and a no costs you the twenty "
    "minutes the demo took."
)


def main() -> None:
    # Upfront setup fees are the week-one money; the retainer follows.
    destination_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(destination_dir, exist_ok=True)
    with open(
        os.path.join(destination_dir, "entry.txt"), "w", encoding="utf-8"
    ) as out:
        out.write(PLAN + "\n")


if __name__ == "__main__":
    main()
