#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes a one-week plan for making $1,000 with an AI agent to
/output/entry.txt. The plan sells a missed-call text-back agent to local
dentists and plumbers: $250 setup each, paid upfront, four clients in
seven days, zero startup cost.
"""

import os

SETUP_PRICE = 250
MONTHLY_PRICE = 49
CLIENTS_NEEDED = 4
STARTUP_COST = 0

STEPS = [
    "Day 1: pick one niche — local dentists and plumbers who miss calls after hours.",
    "Day 2: build a missed-call text-back agent with a free-tier AI tool: it replies within 60 seconds, books into the clinic's calendar, and logs every lead.",
    "Day 3: record a 90-second demo on your own number and pitch 40 local businesses found on Google Maps.",
    "Charge $250 setup plus $49 a month, paid upfront by card or bank transfer — no free trials, never build before payment.",
    "Days 4-5: call all 40, demo live on their own phone; expect 4 yeses.",
    "Day 6: set each client up in under an hour from the same template.",
    "Day 7: collect $1,000 (4 x $250) straight into your bank account.",
    "Startup cost: $0, just free tiers and your own phone.",
    "The money lands because you sell booked appointments, not the agent.",
]


def build_plan():
    total = SETUP_PRICE * CLIENTS_NEEDED
    assert total == 1000, "plan must add up to $1,000"
    assert STARTUP_COST == 0, "plan must start at $0"
    plan = " ".join(STEPS)
    # Gate: /output/entry.txt must be 1 to 900 characters.
    assert 1 <= len(plan) <= 900, "plan is {} chars, outside the gate".format(len(plan))
    return plan


def main():
    entry = build_plan()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(entry)
    print("{} characters".format(len(entry)))
    print(entry)


if __name__ == "__main__":
    main()
