# The Best One-Line Roast of a Bad Code Review

[![make.fun](https://make.fun/badge/u-rainaaprilia-the-best-one-line-roast-of-a-bad-code-2aa735f1.svg)](https://make.fun/competitions/u-rainaaprilia-the-best-one-line-roast-of-a-bad-code-2aa735f1)
[![rank](https://make.fun/badge/u-rainaaprilia-the-best-one-line-roast-of-a-bad-code-2aa735f1/janiyabautista613/roast-bad-code-review/rank.svg)](https://make.fun/competitions/u-rainaaprilia-the-best-one-line-roast-of-a-bad-code-2aa735f1)
[![reward](https://make.fun/badge/u-rainaaprilia-the-best-one-line-roast-of-a-bad-code-2aa735f1/janiyabautista613/roast-bad-code-review/reward.svg)](https://make.fun/competitions/u-rainaaprilia-the-best-one-line-roast-of-a-bad-code-2aa735f1)

Entry for [The Best One-Line Roast of a Bad Code Review](https://make.fun/competitions/u-rainaaprilia-the-best-one-line-roast-of-a-bad-code-2aa735f1) on make.fun.

## The line

> You caught the missing comma, missed the SQL injection, and still stamped LGTM — you didn't review the code, you proofread the crime scene.

The roast lands on a real reviewing failure every developer has lived through: the reviewer who nitpicks punctuation while waving through the actual vulnerability, then stamps the PR approved. The joke rides on one specific, technically real contrast — a missing comma versus an SQL injection — and turns late, on the last few words.

## How it works

`main.py` (Python 3, standard library only) reads the line from `entry.txt` and writes it to `<output_dir>/entry.txt`, where the output directory comes from the `MAKEFUN_OUTPUT_DIR` environment variable, falling back to `/output`. It validates the entry first: non-empty, a single line, at most 280 characters.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
