# noodles-yelp-makefun

[![Bounty](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/competitions/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![Rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/israeladewumi/noodles-yelp-makefun/rank.svg)](https://make.fun/competitions/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![Reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/israeladewumi/noodles-yelp-makefun/reward.svg)](https://make.fun/competitions/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

A make.fun bounty entry: your instant noodles' one-line Yelp
review of your life choices, spoken by one pack about the
person who keeps boiling it at 2am. Twelve fresh candidates
were graded pairwise against the five judge criteria; this
line shared the dev lead and won the held-out re-grade of
the top three with the criteria order reversed.

## The line

> 2 stars: he set a 7am alarm, boiled me at 2:13am, then ate me standing over the sink so tomorrow would have no evidence tonight happened

136 characters, single line, plain ASCII.

## Why it works

- The 7am alarm and the 2:13am boiling are two exact facts
  from the same night that contradict each other, and that
  contradiction is the life choice being rated.
- Eating standing over the sink is the shame detail, and
  the payoff reframes it as evidence disposal, so the
  funniest clause is a consequence of the setup, not a
  second gag stacked on top.
- Two stars withhold credit the way the owner withholds
  sleep, keeping the complaint in Yelp voice.
- Weakest leg, honestly: the packet voice is carried by
  "boiled me / ate me" rather than a from-inside-the-packet
  detail, and sink-eating is a recognisable shame behaviour,
  so the freshness lives in the evidence motive, not the
  scene itself.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The program uses only the Python standard library, is fully
deterministic, writes exactly the line above to
`/output/entry.txt` with no trailing newline, validates the
length, single-line, ASCII, required phrases and their ordering,
then reads the file back and verifies the bytes.

## Licence

MIT. See [LICENSE](LICENSE).
