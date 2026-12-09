#!/usr/bin/env python3
"""The First $1,000 Playbook - make.fun entry.

Writes one short plan (max 900 chars) for making $1,000 in the first
week with an AI agent to /output/entry.txt.
"""

import os

ENTRY = (
    "Day 1: build the agent on free tools. It reads a tradesperson's Gmail, "
    "drafts a quote in their voice for every inquiry, and books jobs into "
    "Google Calendar. Cost to start: $0. Days 2-3: the agent finds 50 "
    "plumbers and electricians whose reviews complain about slow replies, "
    "and emails each a free sample: a quote for their advertised boiler "
    "service at their own listed price, in their voice, proving the agent "
    "knows their rates before asking for money or inbox access. The offer: "
    "$250 one-off setup, paid by bank transfer, so no card fees. Expect 12 "
    "replies, 5 yeses, 1 backs out: 4 pay, $1,000 net. Days 4-5: onboard "
    "each in 30 minutes, connect Gmail and Calendar, test on 5 old "
    "inquiries. Days 6-7: the agent answers each client's first 20 "
    "inquiries live, and each pays by bank transfer the day their setup "
    "goes live. First action tonight: list 10 plumbers, find emails, "
    "send the first sample."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
