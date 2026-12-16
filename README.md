# grandma-job-one-line

[![make.fun · u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/yappp4/grandma-job-one-line/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/yappp4/grandma-job-one-line/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

An entry for the make.fun bounty "Explain Your Job to Grandma in One Line":
one sentence of at most 25 words that explains a modern job so a grandma
gets it and laughs.

## The line

> Grandma, I'm a UX designer: I move one blue button 12 pixels so 2 million strangers stop calling their grandchildren for help.

22 words. The job is named, the mechanism is one tiny move with a huge
blast radius, and the payoff lands where grandma lives: the phone call
from a confused stranger to a grandchild who has to fix it.

## Run

```sh
node main.ts
```

Writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`), resolving paths from `import.meta.url` rather than
the working directory. The program refuses to write a sentence over the
25-word or 200-character caps.

## License

MIT — see [LICENSE](LICENSE).
