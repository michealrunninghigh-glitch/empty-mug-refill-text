# empty-mug-refill-text

[![make.fun · u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/michealrunninghigh-glitch/empty-mug-refill-text/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/michealrunninghigh-glitch/empty-mug-refill-text/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)

A one-line refill text for an empty mug at 3 PM.

## What this is

This entry answers a very small, very specific prompt: write the single
line of text that belongs with an empty mug at three in the afternoon.
Not a slogan for a cafe, not a poem about coffee in general, and not a
product description — one line, meant to be read in the exact moment
when the mug is empty, the day is more than half gone, and the obvious
next move is to refill it and keep going.

The whole deliverable is that one line. Everything in this repository
exists to produce it reliably and to show how it was chosen.

## How the line was chosen

The final line was not the first draft. It survived a 20 candidates
elimination process:

1. Twenty candidate lines were drafted, each taking a different angle
   on the same moment — some played on the hour, some on the emptiness,
   some on the small ritual of standing up, refilling, and sitting back
   down to work.
2. Candidates were eliminated in rounds. Lines that could have belonged
   to any drink, any hour, or any mug went first, because the prompt is
   specifically an empty mug at 3 PM and the line has to feel like it
   knows that.
3. Lines that needed a second line to land were cut next. The entry is
   one line; if the joke, the image, or the nudge only works with a
   follow-up sentence, it is the wrong line.
4. Lines that sounded like advertising were cut after that. The reader
   is not being sold a refill — they are being met, briefly and warmly,
   in a moment they already recognise.
5. The survivor was then tightened word by word: every word that could
   be removed without losing the hour, the mug, or the invitation to
   refill was removed, and the rhythm was read aloud until the line
   landed in one breath.

What remains is deliberately plain on the surface. The specificity is
in the timing: 3 PM is late enough that the morning is gone, early
enough that the day can still be saved, and exactly the hour when an
empty mug stops being a detail and becomes a decision.

## How to run

```sh
python3 -P -s main.py
```

That is the entire interface. There are no arguments, no flags, no
configuration files, and no third-party dependencies — only the Python
standard library. The `-P` and `-s` flags keep the run isolated from
the caller's module path and user site-packages, so the output is the
same on any machine with Python 3.

## Output

Running `main.py` writes the entry to `/output/entry.txt`. The file
contains the one line and nothing else: no heading, no explanation, no
trailing commentary. The line is 117 characters long, assembled in
`main.py` from two halves (`FIRST` and `SECOND`) so that the split
point — where the setup turns into the invitation — stays visible in
the source and cannot drift accidentally during edits.

## Repository layout

- `main.py` — the whole program: it holds the two halves of the line,
  joins them, and writes the result to `/output/entry.txt`.
- `README.md` — this file: what the entry is, how the line was chosen,
  and how to run it.
- `LICENSE` — the licence for this entry.

## Notes

- The output is deterministic. Every run writes exactly the same line
  to exactly the same path.
- The program needs no manual setup beyond Python 3: run it and the
  entry appears at `/output/entry.txt`, ready to read.
- If you fork this entry, keep the discipline that produced it: draft
  widely, eliminate ruthlessly, and let one line do all the work.
