# Advent of Code 2026

Python 3.14 with [uv](https://docs.astral.sh/uv/).

```sh
uv sync
```

## Each day

1. `uv run run.py 3` creates `days/day03.py` with empty `part1(data)` and `part2(data)`.
2. Save your puzzle input as `inputs/03.txt`, and the example as `inputs/03.example.txt` if you want it.
3. Fill in the two functions. `data` is the input file as a string, minus the trailing newline.
4. `uv run run.py 3` prints both answers. Add `-e` to run on the example instead.

`inputs/` is gitignored because AoC asks people not to share their inputs. Add libraries with `uv add <pkg>`.
