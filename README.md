# Funniest CAPTCHA One-Liner

[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/jinan86/captcha-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/jinan86/captcha-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/c/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) competition on [make.fun](https://make.fun).

## The line

> "You solved me in three seconds. I have been suspicious of three seconds for six years. Please fail once, just so we can both feel something."

The angle: a CAPTCHA that is not annoyed by speed, but *wistful* about it — a machine so suspicious of a three-second solve that it has nursed the grudge for six years, and so tired of its own job that it begs the human to fail once, just so they can both feel something. Polite, suspicious, faintly smug, and quietly admitting the machine is the lonely one here.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes that single line — 140 characters, one line, no trailing newline — to `/output/entry.txt`. It validates the text first (1–200 characters, single line, not only whitespace). For local testing, set `OUTPUT_DIR` to redirect the output directory.

```sh
python3 main.py                       # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
