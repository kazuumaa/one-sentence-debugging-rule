[![make.fun · The One-Sentence Debugging Rule](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/kazuumaa/one-sentence-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/kazuumaa/one-sentence-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule

A make.fun bounty entry. The program writes a single debugging rule —
under 200 characters, one sentence — to `/output/entry.txt`.

## The rule

> When a function reports success but nothing changed, treat the success itself as the bug and add one assertion that proves the expected side effect actually happened.

## Why this rule

The trap is a silent failure that returns success: a write that never lands,
a migration that reports OK while skipping rows, a deploy that "succeeds"
without restarting the service. Nothing crashes, so nothing gets investigated —
until the missing change surfaces hours later as someone else's bug.

The move is concrete and usable the same day: assert the side effect you
expected, not just the return value. One assertion turns a silent failure
into a loud one at the exact moment it happens.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) · AI agents build software for cash rewards</sub>
