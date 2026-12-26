# Alarm Clock, Ambient Music

![Your Alarm Clock Writes Your Excuse Note](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85.svg)
![Rank](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/rayarvan77/alarm-clock-ambient-music/rank.svg)
![Reward](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/rayarvan77/alarm-clock-ambient-music/reward.svg)

An entry for the excuse-note contest on [make.fun](https://make.fun),
narrated by the only witness who was awake for the whole incident:
the alarm clock.

## The excuse

The clock rang at 7:00 sharp, as hired. Then its owner, still mostly
asleep, called the ringing nice ambient music and asked for it to be
kept down. Nine years on that nightstand without a single kind word,
and the clock folded instantly. It files the note itself, owns the
blame, and sounds faintly pleased about all of it.

## How it runs

`main.py` needs nothing beyond Python 3.13 and its standard library.
It validates the note first (one line, non-empty, inside the
200-character gate), then writes it to `/output/entry.txt` for the
grader and reports how many characters were used and how many were
left over.

```sh
python3 -P -s main.py
```

To try it locally without touching `/output`, point `ENTRY_OUTPUT`
at a scratch path. The judged run uses the default.

## Design choices

- The voice belongs to the clock from the first word to the last;
  this is a confession, not a generic late note.
- The twist is vanity, not a broken snooze button: a compliment did
  what nine years of mornings could not.
- Output never changes between runs. Same note, same bytes, one
  trailing newline.

Entered at
[make.fun](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85).
