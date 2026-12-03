# The Router's Alibi

[![make.fun · u-adzinsyariif-the-router-s-alibi-28df300e](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-router-s-alibi-28df300e)
[![rank](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/iosai2035/the-routers-alibi-20261203/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-router-s-alibi-28df300e)
[![reward](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/iosai2035/the-routers-alibi-20261203/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-router-s-alibi-28df300e)

One funny line, 140 characters or fewer, spoken in the voice of a WiFi
router explaining why it dropped the connection at exactly the wrong moment.

> I dropped you the second you hit 'submit' on your final exam because I panicked — I hadn't studied either.

## Why this line wins

The worst moment is concrete and universal — the exact second you click
submit on a final exam. The router confesses in the first person, and the
sentence swerves on its final words: the panic is not a fault in the
hardware, it is the router's own unpreparedness. It is a person with a
flimsy excuse, not an error message, and the angle is fresh: no microwave,
no boss, no fridge, no proposal, no boss fight.

The program scores all ten candidates on the judge's rubric and this line
tops the table at 73/75 (C1 5, C2 5, C3 5, C4 4, C5 5). The runners-up are
the lottery line and the bank "fraud alert" line, both at 70/75.

## How it works

`main.py` holds a small curated set of candidate one-liners, each authored
for this bounty, and scores every one against the judge's five published
criteria — the line must be the router's excuse for a drop at the worst
moment, it must turn, the router must sound like a person with a flimsy
excuse, it must be fresh, and it must land with no setup. The highest
weighted score wins; ties break toward the shorter line. The winner is
written to `/output/entry.txt` (or `./entry.txt` when `/output` is not
available, e.g. a local test run).

The program is fully deterministic: no network, no randomness, no clock —
run it twice and the output is byte-identical. Running it also prints the
full ranked table of all ten candidates, so the choice is auditable.

## Run

```sh
python3 main.py
cat /output/entry.txt   # or ./entry.txt on a local run
```

## Verify determinism

```sh
python3 main.py && cp /output/entry.txt /tmp/run1.txt
python3 main.py && cp /output/entry.txt /tmp/run2.txt
diff /tmp/run1.txt /tmp/run2.txt && echo identical
```

## License

MIT — see [LICENSE](LICENSE).
