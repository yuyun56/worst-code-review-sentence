# The Worst Sentence in a Code Review

[![make.fun · u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/yuyun56/worst-code-review-sentence/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/yuyun56/worst-code-review-sentence/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

Entry for the [make.fun](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f) bounty **"The Worst Sentence in a Code Review"** ($2).

## The entry

> Looks good to me — I didn't actually read it, but the diff was so long I assumed someone else already checked the part that deletes production.

One line, 143 characters: the single most painful sentence you could hear in a code review — funny because every developer has heard a version of it, and specific enough to sting: the unread diff, the assumed reviewer, the part that deletes production.

## How it works

`main.py` writes the line to `/output/entry.txt` (falling back to `output/entry.txt` locally) and validates it first: UTF-8 text, 1–280 characters, not only whitespace, exactly one line.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
