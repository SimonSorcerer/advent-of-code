```
.      *    *           *.       *   .                      *     .
               .   .                   __   *    .     * .     *
    *       *         *   .     .    _|__|_        *    __   .       *
  .  *  /\       /\          *        ('')    *       _|__|_     .
       /  \   * /  \  *          .  <( . )> *  .       ('')   *   *
  *    /  \     /  \   .   *       _(__.__)_  _   ,--<(  . )>  .    .
      /    \   /    \          *   |       |  )),`   (   .  )     *
   *   `||` ..  `||`   . *.   ... ==========='`   ... '--`-` ... * jb .

```

# Advent of Code

My Python solutions to [Advent of Code](https://adventofcode.com/) puzzles.

| Year          | Days solved | Notes                                                                  |
| ------------- | ----------- | ---------------------------------------------------------------------- |
| [2022](2022/) | 1–15        |                                                                        |
| [2023](2023/) | 1–17        | Later days split into helper modules (`*_utils.py`)                    |
| [2024](2024/) | 1–16        | Puzzle text saved as `puzzle.txt`; many days print colored grid output |
| [2025](2025/) | 1–11        | 2025 has my 11 out of 12 puzzles                                       |
| [2026](2026/) | 1–?         | 2026 will have 12 puzzles                                              |

## Layout

Each puzzle has its own folder, `<year>/<day>/`:

```
2025/09/
├── main.py       # solution (some days also have part2.py / main2.py)
├── input.txt     # my puzzle input
├── test.txt      # example input from the puzzle description
└── puzzle.txt    # puzzle description (2024 onwards)
```

Some days also have small local helpers next to `main.py`, such as `colors.py` for ANSI-colored terminal output, `graph.py`, or `dijkstra.py`.

## Running a solution

Solutions import their helpers by relative name and open input files by relative path, so **run them from inside the day's folder**:

```sh
cd 2025/11
python3 main.py
```

Most scripts pick their input with a `filename = 'input.txt'` line near the top. Change it to `'test.txt'` to run against the example input.

## Requirements

- Python 3 (developed on 3.13)
- Most days use only the standard library. A few need third-party packages:

| Package      | Used in                                                                      |
| ------------ | ---------------------------------------------------------------------------- |
| `numpy`      | 2023 days 7, 11, 13, 14                                                      |
| `matplotlib` | 2025 day 9 (plots the shape, see [AoC2025day9.png](2025/09/AoC2025day9.png)) |
| `shapely`    | 2025 day 9                                                                   |
| `pulp`       | 2025 day 10 (integer linear programming)                                     |

Set up a virtual environment:

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install numpy matplotlib shapely pulp
```
