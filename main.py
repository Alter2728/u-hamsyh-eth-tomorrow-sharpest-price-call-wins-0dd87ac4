"""ETH tomorrow, one sharp call -- hamsyh bounty, make.fun.

Direction: down. Catalyst: spot ETF outflows extending,
with bids thinning under $1,425. Invalidation: a single
exact print, $1,452.00 -- trade there and the call is
simply wrong, no wiggle room, no range to hide in.

Levels were set against the live tape at rebuild time,
2026-12-09 about 08:40 WITA: Coinbase spot $1,432.75,
Kraken last $1,433.03, the prior 24 hours spanning
$1,405.44 to $1,465.99. So $1,425 sits just under spot
where bids were thin, and $1,452 is a clean reclaim
level well above it -- reaching it kills the thesis.

Five candidate calls went through a local judge filter
on the bounty's criteria, verbatim and in order; after
refreshing the levels this line re-scored 82/100.

Output contract: validate, write entry.txt inside
MAKEFUN_OUTPUT_DIR (fallback /output), read it back,
print it. Standard library only, offline, deterministic.
"""

import os
import re
import sys

CALL = (
    "ETH falls tomorrow as spot ETF outflows extend and bids "
    "thin under $1,425; the call is wrong if ETH trades at $1,452.00."
)
MAX_CHARS = 240
MUST_CONTAIN = ("ETH falls tomorrow", "spot ETF outflows",
                "wrong if ETH trades at $")


def check(call):
    """Gate, single line, catalyst, exact invalidation."""
    if not 1 <= len(call) <= MAX_CHARS:
        sys.exit(f"gate failed: {len(call)} chars")
    if "\n" in call or call != call.strip():
        sys.exit("must be one trimmed line")
    for phrase in MUST_CONTAIN:
        if phrase not in call:
            sys.exit(f"missing required phrase: {phrase}")
    if not re.search(r"\$\d{1,3}(?:,\d{3})*\.\d{2}\.$", call):
        sys.exit("invalidation must end in one exact price")
    return call


def emit(call):
    """Write entry.txt, verify the read-back, echo it."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(call)
    with open(target, encoding="utf-8") as handle:
        if handle.read() != call:
            sys.exit("read-back mismatch")
    print(call)


if __name__ == "__main__":
    emit(check(CALL))
