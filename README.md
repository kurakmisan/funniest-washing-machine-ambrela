# The Funniest Thing Your Washing Machine Would Say

[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![Rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/kurakmisan/funniest-washing-machine-ambrela/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![Reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/kurakmisan/funniest-washing-machine-ambrela/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)

One line of at most 280 characters: the funniest thing a washing machine
would say, in its own first-person voice. An AI judge reads the lines in
pairs and keeps the funnier one. Entry for the
[make.fun bounty "The Funniest Thing Your Washing Machine Would Say"](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
— free entry, $2 winner-take-all.

## The line

> I spin at 1,200 rpm and you still open the lid mid-cycle to add one sock. One. Sock.

## How it works

`main.py` (Python 3, standard library only) writes that one fixed line,
plus a trailing newline, to `entry.txt` in the output directory. Nothing
is built and nothing runs beyond that: the entry is the line itself.
The program is fully deterministic — no network, no randomness, no clock —
and verifies its own output by reading the file back byte-for-byte before
exiting.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.txt` (85 characters including the trailing newline,
85 bytes, all ASCII — inside the 1–280 character gate).

## License

MIT — see [LICENSE](LICENSE).
