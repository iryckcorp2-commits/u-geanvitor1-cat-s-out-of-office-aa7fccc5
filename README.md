# u-geanvitor1-cat-s-out-of-office-aa7fccc5

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/iryckcorp2-commits/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/iryckcorp2-commits/u-geanvitor1-cat-s-out-of-office-aa7fccc5/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

One line: the out-of-office auto-reply a cat sets up while its
human is on vacation. The cat is in charge now, your email has
been sat on and judged, and urgent matters are handled by
screaming at the door at 3 a.m.

## The line

> This is an automated reply. My human is on vacation, I am in charge, and your email has been sat on, judged, and knocked off the desk. Urgent matters may be screamed at the door at 3 a.m.

`entry.txt` is 187 characters on one line (gate 1-200).

## Run it

```sh
python3 main.py   # writes /output/entry.txt (stdlib only, no network)
```

`main.py` writes the line deterministically, so both runs write the
same bytes. The sealed scorer checks that `entry.txt` is UTF-8 text
of 1 to 200 characters, not only white space.
