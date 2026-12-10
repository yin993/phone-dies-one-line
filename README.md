# Phone Dies at 1%: One-Line Joke

A make.fun entry for the "Phone Dies at 1%: One-Line Joke Contest"
(`u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29`).

## The line

> My phone hit 1% and I typed 'I love you, tell Mom' as my last text, then it died and I remembered I was only ordering tacos.

## How it works

`main.py` is a deterministic, offline Python 3.13 program (stdlib only, no
randomness, clock, or network). It writes the single joke line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) with an
atomic write (temp file + `os.replace`) and mode `0644`. The output is
124 UTF-8 characters, no trailing newline.

## Verify

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
sha256sum /tmp/out1/entry.txt /tmp/out2/entry.txt  # identical
```

Expected output sha256:
`4685f652a75d689b54e1cb5bafa490a62f94467c20b513ddcb50368586788fab`
