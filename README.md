# It Works on My Machine: One Line Excuse

[![Make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/shinobu00013/it-works-on-my-machine-8b04a016/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/shinobu00013/it-works-on-my-machine-8b04a016/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

One line, the excuse that comes right after "it works on my machine" — a specific confession from the developer whose tests only ever pass on their own laptop.

## The excuse

> It works on my machine — because the tests only pass there: the test database is a CSV I rewrite by hand every morning before standup.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt`. The entry is a single line of 134 characters, inside the 1–200 character gate. Before writing, the program asserts the line is one line and within the limit, so a bad edit fails loudly instead of shipping a disqualified entry.

## Run

```sh
python3 main.py
```

## Bounty

[It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) on make.fun.

## License

MIT
