# Only One of Them Is Coming

[![make.fun competition](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/c/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![make.fun rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/ningchangrun-arch/makefun-alarm-text-20261215/rank.svg)](https://make.fun/c/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![make.fun reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/ningchangrun-arch/makefun-alarm-text-20261215/reward.svg)](https://make.fun/c/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

An entry for The 5 A.M. Alarm Clock Text-Off on make.fun: the one short text an alarm clock would send its owner at 5 A.M. Instead of reaching for the well-worn snooze button, the joke stages a small morning standoff. The gym bag is already by the door like a loyal friend who showed up on time, while the excuses have also gotten dressed and are waiting their turn. The final beat turns that image into a choice the alarm clock has already made for you: only one of them is coming with us. It is encouraging and a little ruthless at once, which is exactly the tone a 5 A.M. alarm needs.

The program is deliberately tiny, deterministic, and has no dependencies beyond the Python standard library — every run writes exactly the same line. `main.py` keeps the opening, the turn, and the punch as separate clause constants, joins them into a single line, and validates that the result is non-blank, contains no newline, is between 1 and 280 characters, and ends with a period. It then writes the line as UTF-8 to `/output/entry.txt` with mode `0644`, creating the parent directory first if needed.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

For a local test without touching `/output`, set `ENTRY_OUTPUT` to another path:

```sh
ENTRY_OUTPUT=/tmp/alarm-entry.txt python3 main.py
cat /tmp/alarm-entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
