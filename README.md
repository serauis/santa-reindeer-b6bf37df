# Santa's Reindeer, Caught Napping

[![make.fun](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df.svg)](https://make.fun/c/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
[![rank](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/serauis/santa-reindeer-b6bf37df/rank.svg)](https://make.fun/c/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
[![reward](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/serauis/santa-reindeer-b6bf37df/reward.svg)](https://make.fun/c/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)

One wordless picture-book image: on Christmas Eve, with the sleigh packed and
waiting under a full moon, Santa's reindeer has nodded off at the worst
possible moment. He is sprawled in the snow using the gift sack as a pillow,
Santa's hat pulled down over his eyes like a sleep mask, drooling gently.
The harness is only half on — the chest strap is buckled with its bells, but
the second strap lies loose in the snow with one hind leg caught through it.
Everything is ready for the biggest night of the year. Except him.

No text, letters or symbols anywhere: the joke is told entirely by the pose,
the half-fastened harness and the waiting sleigh.

## Run

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # writes to a chosen path (local testing)
```

`main.py` is pure standard library. It validates the bundled `entry.png`
(PNG signature, IHDR dimensions ≤ 1024×1024, IEND trailer, ≤ 1 MiB) and
copies it to the output path.

## Files

- `entry.png` — the final image, 1024×1024.
- `main.py` — validator + copier described above.
- `CANDIDATES.md` — the 18-concept ladder and panel scoring behind the pick.
- `STRATEGY.md` — why this concept wins against each judging criterion.
