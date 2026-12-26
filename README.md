[![make.fun · u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![rank](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/thanhvu261090/makefun-u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/rank.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![reward](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/thanhvu261090/makefun-u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/reward.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)

# Battery at 12 Percent: The Funniest One-Line Excuse

A tiny stdlib-only Python program that writes one original, punchy excuse
a phone battery gives its owner for dying at 12 percent, to `entry.txt`
(UTF-8, single line, 1–140 characters) in `MAKEFUN_OUTPUT_DIR`
(default `/output`), and prints it.

## Run

```sh
python3 -P -s main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/battery12-test python3 -P -s main.py
cat /tmp/battery12-test/entry.txt
```

No dependencies beyond the Python standard library. The output is
deterministic: every run writes and prints the same single line.

## License

MIT — see [LICENSE](LICENSE).
