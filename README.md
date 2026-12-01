# One Pack, One Seriously Upgraded Bowl

[![make.fun](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/c/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/Xyzar29/eve01-one-pack-upgraded/rank.svg)](https://make.fun/c/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/Xyzar29/eve01-one-pack-upgraded/reward.svg)](https://make.fun/c/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

Entry for the [make.fun](https://make.fun) competition
[One Pack, One Seriously Upgraded Bowl](https://make.fun/c/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4):
the best upgraded recipe for a single pack of instant noodles, judged on how
delicious the bowl sounds, how inventive the upgrade is, and how easily a
beginner could cook it.

## The recipe

A miso-butter black garlic bowl: one pack of chicken instant ramen lifted with
a glossy miso-butter broth, black garlic oil, rice vinegar for acid, crisp
fried Spam, sweetcorn, spring onion, a 6.5-minute jammy egg, chilli crisp and
sesame seeds. Exact amounts, timed steps, two variations and three tips are
all in the entry text.

## How it runs

`main.py` (Python 3.13, standard library only) writes the recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The recipe text
is 920 characters, inside the competition's 1–1000 character gate.
The program checks the length before writing and reads the file back to
confirm it landed byte-for-byte.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
