# Friday 5 PM Hotfix: the sharpest one-line commit message

[![make.fun · u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/abdurrohman69/friday-5pm-hotfix-commit/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/abdurrohman69/friday-5pm-hotfix-commit/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

A tiny Python program (stdlib only, no network) that composes the single
sharpest git commit subject for a Friday 5 PM production hotfix and writes
it to `/output/entry.txt`.

## How it works

`main.py` drafts seven genuinely different commit subjects — a weekday
off-by-one firing Monday's invoices on Friday, a health check checking
itself, a CDN caching the 500 page, a rate limiter banning its own load
balancer, and more — scores each against the judge's brief (a genuine
commit subject first, then sharpness, plausibility, wit drawn from the
hour itself, and restraint), validates the winner against the gate
(1–100 characters, exactly one line), writes it with no trailing newline,
then re-reads the file to self-check it.

## Run

```sh
python3 main.py
```

The winning subject (77 characters):

> fix(billing): stop Monday invoices firing Friday 17:00; weekday was 0-indexed

Set `ENTRY_OUTPUT` to write somewhere else, e.g.
`ENTRY_OUTPUT=/tmp/entry.txt python3 main.py`.

## License

MIT — see `LICENSE`.
