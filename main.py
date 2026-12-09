#!/usr/bin/env python3
"""The First $1,000 Playbook — writes one short plan to /output/entry.txt.

Pure stdlib. The plan: an AI agent that texts back missed calls for local
plumbers, sold as a $250 setup, four sign-ups in the first week.
"""

import os

TEXT = (
    "Day 1: build one demo — an AI agent that texts back any missed call "
    "within 60 seconds and books the job straight into the plumber's "
    "calendar. Cost to start: $0, on a free Twilio trial and a free agent "
    "host. Days 2-3: the agent finds 200 local plumbers on Google Maps "
    "with no online booking, pulls each owner's mobile, and texts a "
    "2-line invite: call the demo number, hang up, watch it text you "
    "back. Expect 20 replies, 12 live demos, 5 paying. Days 4-6: 15-minute setup "
    "calls where the agent installs the same text-back on their real "
    "number. Charge $250 setup per plumber, paid by card on a Stripe "
    "link at the end of the call; Stripe takes 2.9% + 30c and the money "
    "lands in 2 days. Five sign-ups = $1,250 in sales, $1,194 after fees "
    "and $18 of Twilio credit — past $1,000 net inside the week. "
    "Start today: pick 20 plumbers and build the demo number."
)


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to {out_path}")


if __name__ == "__main__":
    main()
