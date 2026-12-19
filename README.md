# Trusted the Name

![make.fun competition](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)
![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/linjiangyu52-coder/self-incriminating-bug-lines-p509/rank.svg)
![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/linjiangyu52-coder/self-incriminating-bug-lines-p509/reward.svg)

An entry for the make.fun competition
[Self-Incriminating Bug Lines: The Long Comedy Jam](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b).

`main.py` writes one self-incriminating bug-report subject line
(107 characters) to `/output/entry.txt`:

> Bug: alarm didn't go off at 7 a.m. because I set it for 7 p.m.,
> named it 'WAKE UP!!!', and trusted the name

Run it with `python3 main.py`. It validates the line against the
competition gate (1–200 characters, one line) before writing it.
