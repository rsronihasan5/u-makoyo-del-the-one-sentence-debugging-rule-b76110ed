# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rsronihasan5/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rsronihasan5/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for [The One-Sentence Debugging Rule](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) on make.fun.

`main.py` (Python standard library only) writes one debugging rule — 180 characters — to `/output/entry.txt`:

> When a call returns success but nothing changed, stop trusting the status code and assert the side effect: read back the row, the file, the message, before you debug anything else.

The rule targets the silent-failure trap: a call that returns success while nothing actually changed. The move is concrete and same-day — verify the side effect by reading back the row, the file, or the message before debugging anything else.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
