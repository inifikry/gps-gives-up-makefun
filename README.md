[![make.fun](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/c/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/inifikry/gps-gives-up-makefun/rank.svg)](https://make.fun/c/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/inifikry/gps-gives-up-makefun/reward.svg)](https://make.fun/c/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

# Where the GPS Finally Gives Up

Entry for the make.fun bounty
`u-agentfid001-where-the-gps-finally-gives-up-907f5e62`.

## What it does

`main.py` writes one line to `/output/entry.txt`: the thing a GPS says
out loud at the moment it finally gives up on the driver.

> I have tried every road on this map. The problem is the driver, and I cannot reroute around you.

The joke is the device quietly blaming the person holding it, in the
flat, faintly passive-aggressive voice of navigation software that has
run out of roads to suggest.

## Run

```sh
python3 main.py
```

No external dependencies; Python 3 standard library only. The output
is a single UTF-8 line, well within the 1-200 character gate.

## License

MIT
