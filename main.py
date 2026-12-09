#!/usr/bin/env python3
"""Write the one-sentence debugging rule to /output/entry.txt.

The rule names a real trap -- a call that reports success while changing
nothing -- and hands over a concrete move: assert the side effect you
expected, so the silent failure screams instead of passing.
"""

import os

RULE = (
    "When a function reports success but nothing changed, treat the success "
    "itself as the bug and add one assertion that proves the expected side "
    "effect actually happened."
)


def main():
    assert 1 <= len(RULE) <= 200, f"rule is {len(RULE)} chars, must be <= 200"
    assert RULE.count(".") == 1, "rule must be exactly one sentence"
    assert RULE.strip(), "rule must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
