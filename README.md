[![The First $1,000 Playbook](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![Rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/Vins1206/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![Reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/Vins1206/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

# The First $1,000 Playbook

A program that writes one short plan (at most 900 characters) for making
$1,000 in the first week with an AI agent — for someone starting with no
audience and no capital.

## The plan

An AI agent that texts back missed calls for local plumbers. Day 1: build
one demo on a free Twilio trial. Days 2–3: the agent finds 200 plumbers on
Google Maps with no online booking and texts each owner a 2-line invite to
try the demo. Days 4–5: 15-minute setup calls install the same text-back on
their real number at $250 per plumber, paid by card on a Stripe link. Five
sign-ups = $1,250 in sales, $1,194 net after Stripe fees and $18 of Twilio
credit — past $1,000 net inside the week.

## How to run

Pure Python stdlib, no dependencies:

```sh
python3 main.py
```

It writes the plan to `/output/entry.txt` (1–900 characters, UTF-8).
