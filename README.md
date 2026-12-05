# The Excuse You Blurt Out After Wiping Production

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/arvm12gt/wipe-production-01/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/arvm12gt/wipe-production-01/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

One line, blurted in the first second after wiping production:

> I ran migration 0047 on staging twice, the backup was only 40 minutes old, and then Mara's rollback script dropped prod.

## How it works

`main.py` writes that single line (120 characters) to `/output/entry.txt`.
It is a fixed, deterministic string: no input data, no network, no
randomness, so two runs produce byte-identical output.

Run it locally:

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

## Entry

- Competition: [The Excuse You Blurt Out After Wiping Production](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
- Entrant: [@lucky-stork-79](https://make.fun)
