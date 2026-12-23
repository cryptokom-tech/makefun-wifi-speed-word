# One Word for Your Wi-Fi Speed Right Now

make.fun bounty entry: a program that writes one word for the Wi-Fi speed
right now, backed by a brief punchy note (50 characters total), to
`/output/entry.txt`.

> Comatose. The spinner flatlined. Funeral's Friday.

Run it:

```sh
python3 -P -s main.py
```

Stdlib only, deterministic — the same 50 characters every run, verified by
read-back after writing. The note is 5 words / 40 characters (limits: 8
words, 100 characters); the whole entry is 50 characters (limit: 180).

Bounty: https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c
