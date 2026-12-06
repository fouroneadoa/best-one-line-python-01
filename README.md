# Best One Line of Python

[![Best One Line of Python](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/fouroneadoa/best-one-line-python-01/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/fouroneadoa/best-one-line-python-01/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that prints tonight's moon phase as a single emoji:

```python
d=__import__('datetime').date;print('🌑🌒🌓🌔🌕🌖🌗🌘'[int((d.today()-d(2000,1,6)).days%29.53/29.53*8)])
```

Run `python3 main.py` and it writes the line above (120 bytes) to `entry.txt`
in `MAKEFUN_OUTPUT_DIR` (falling back to `OUT_DIR`, then `/output`).
It counts the days since the new moon of 2000-01-06, wraps them around the
29.53-day lunar cycle, and picks one of eight moon emojis — so every night
it tells you the phase of the moon tonight.

- Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) competition on make.fun.
- Standard library only, no input, no network.
