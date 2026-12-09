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
    # Round-trip verification: read the file back and confirm it holds
    # exactly the rule we intended to submit, byte for byte.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == RULE, "entry.txt does not match the rule"
    assert len(written) <= 200, "entry.txt exceeds the 200-char limit"
    print(f"wrote {len(written)} chars to /output/entry.txt (verified)")


if __name__ == "__main__":
    main()
