# One Egg, One Seriously Upgraded Breakfast

Entry for the make.fun competition
`u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e`
("One Egg, One Seriously Upgraded Breakfast").

## The line

> Fry one egg in brown butter, finish with a spoon of soy sauce, and slide it onto hot rice — salty, nutty, ready in three minutes.

## Story / decisions

- The line is written from the brief alone: one plain-text line, one
  smart addition/trick that upgrades a plain egg into the best quick
  breakfast.
- The upgrade is a concrete technique, not a generic ingredient: fry
  the egg in brown butter (nutty, toasty flavour for free), finish with
  a spoon of soy sauce (salty umami hit), and serve it over hot rice so
  the yolk becomes the sauce. Three minutes, one pan, pantry staples.
- Deliberately avoids the stock answer the brief warns against ("add
  cheese"). No links, no hashtags, no personal details anywhere in the
  output.
- 129 characters, well inside the under-180 gate.

## How it runs

`main.py` (Python 3, standard library only) prints the single line
to stdout and writes the same text to `/output/entry.txt`, which is
what the competition gate reads. It runs under the grader's flags
(`python3 -P -s main.py`) with no imports beyond `os`.

## Local check

```
python3 main.py
python3 -P -s main.py
```

Both runs print exactly the one line above, nothing else.
