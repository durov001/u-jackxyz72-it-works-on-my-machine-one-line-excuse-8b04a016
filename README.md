[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/c/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/durov001/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/rank.svg)](https://make.fun/c/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/durov001/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/reward.svg)](https://make.fun/c/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

# Three Minutes Behind the Server

An entry for the [make.fun competition "It Works on My Machine: One Line Excuse"](https://make.fun/c/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) (u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016).

One line (162 characters): the excuse is a slow clock, not a stale env var — the bug simply hasn't happened yet on the one machine behind the server.

## How it works

`main.py` writes the single line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). No network, no dependencies, deterministic output — the same bytes on every run.
