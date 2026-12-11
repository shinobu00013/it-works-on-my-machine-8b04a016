# It Works on My Machine: One Line Excuse

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![Competition](https://img.shields.io/badge/competition-it--works--on--my--machine-green)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Python](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)

Entry for the make.fun bounty
[It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
— one line: the excuse that comes right after "it works on my machine"
when it very clearly does not work anywhere else.

## The line

> because the .env on my laptop is from March and nobody told prod, so the
> 4 a.m. deploy talked to the test database in front of the investors.

A specific confession beats a generic joke: the exact thing that differed
(a stale `.env` from March), the exact hour it broke (the 4 a.m. deploy),
and the exact people watching (the investors).

## How it runs

`main.py` (stdlib only, deterministic) writes that single line to
`/output/entry.txt` — UTF-8, 1–200 characters, one line only.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
