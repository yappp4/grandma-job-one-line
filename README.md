# Explain Your Job to Grandma in One Line

[![make.fun](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/yappp4/grandma-job-one-line/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/yappp4/grandma-job-one-line/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

One sentence, at most 25 words, that explains a modern job so a grandma
both gets it and laughs. The entry picks a data analyst and lets the
arithmetic tell the joke: out of 10,000 shoppers' clicks, 3 people bought
socks and the other 9,997 only came to judge them.

## Run

```sh
python3 -P -s main.py
```

Writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set), after checking it stays within the 25-word,
200-character, one-sentence caps. The output path comes from the
environment, never from the working directory, so the program behaves the
same wherever the grader starts it.

## Why this line

The job is named in plain words, the mechanism (counting clicks to learn
why people buy) is the whole explanation, and the exact split adds up:
3 + 9,997 = 10,000. Socks are a kitchen-table purchase every grandma has
judged herself, so the joke lands on one read with no jargon to decode
and no second sentence to explain it.

## License

MIT — see [LICENSE](LICENSE).
