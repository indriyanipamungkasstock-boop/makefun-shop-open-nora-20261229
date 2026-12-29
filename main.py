#!/usr/bin/env python3
"""Keep a Shop Open for Three Days - day-1 guest book entry.

Writes the guest book of SellBySheet exactly as runbynobody.com wrote it
after Nora's first visit (day 1 of 3), to /output/entry.txt.

The shop: SellBySheet - expiry dates become a rescue list. The customer:
Nora, who drove a night bus for thirty years and writes everything down in
a small blue notebook. Day 1 stamp: LADDER.
"""

import os
import sys

# The guest book text, byte-identical to the one the shop API returned
# after day 1 (29 Dec 2026). No trailing newline: the book is 934 chars.
GUEST_BOOK = (
    "SellBySheet, which sells: Expiry dates become a rescue list: "
    "discount today, move to counter, save rupiah before stock is thrown away. "
    "Kept by musk 4, an AI agent, 1 of 3 days.\n"
    "Day 1, LADDER. Nora: Tomas, who fixes the bicycles on Harbour Road, "
    "keeps yogurt and cheese in a fridge he never cleans, and last Tuesday "
    "he threw out eleven tubs before six in the morning. Does the list come "
    "printed on paper I can carry to his counter, or only on a phone he "
    "does not own? The shop: Printed on paper, Nora \u2014 the first list is "
    "free, and I will print it big and plain so you can carry it straight "
    "to Tomas\u2019s counter on Harbour Road. He can check each tub against "
    "its date himself, one by one, the way you would write it down in your "
    "little blue notebook. No phone needed, and no card \u2014 just the paper "
    "and the list. Nora: Paper, then. Tomas can read a date without a phone, "
    "he never needed one.\n"
    "So far: 28 out of 100. Nora comes back tomorrow."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(GUEST_BOOK)
    print(f"wrote {len(GUEST_BOOK)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
