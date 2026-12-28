# Game of Life

Conway’s Game of Life on a board of 96 × 45 cells. The edges wrap round, so a glider that leaves one side comes back on the other. It starts with a random board and also has a Gosper glider gun, an R-pentomino and a single glider.

![The glider gun after 75 generations](screenshots/game_of_life-desktop.png)

![A random board after 30 generations](screenshots/random-desktop.png)

*Screenshot source: desktop stand-in (`tools/casioplot.py`). Text and colours may differ slightly on the calculator.*

## Running it

* **Calculator:** copy `game_of_life.py` to the calculator (see [docs/transfer.md](../../docs/transfer.md)) and run it from the Python app.
* **Desktop:** from the repository root, run `PYTHONPATH=tools python programs/game_of_life/game_of_life.py`. A window opens and reads the keys.
* **Browser runner:** it cannot read keys, so it only shows the first board.

## Rules

Each cell is alive or dead and has eight neighbours. All cells change at the same time:

* A live cell with two or three live neighbours stays alive.
* A dead cell with exactly three live neighbours becomes alive.
* Every other cell is dead in the next generation.

## Controls

| Key | Action |
|---|---|
| EXE or OK | Pause or carry on |
| Right | Step one generation while paused |
| Up | Start the next pattern: random, glider gun, R-pentomino, glider |
| BACK | Quit |

The program checks the keys once per generation. If a short press is missed, hold the key until the board changes.

The glider gun fires gliders until they wrap round the board and hit it, after which the pattern breaks up.

## Settings

| Constant | Default | Effect |
|---|---|---|
| `START` | `0` | First pattern: 0 random, 1 glider gun, 2 R-pentomino, 3 glider |
| `DENSITY` | `0.3` | Chance a cell starts alive in the random pattern |
| `ALIVE`, `TEXT` | green, black | Colours of live cells and of the status line |

## How it works

Each row of 96 cells is stored as four whole numbers of 24 bits, one bit per cell. The program adds up the neighbours of all 24 cells in a number at once with bit operations, so one generation needs a few hundred of these steps and no loop over single cells. After each step it redraws only the cells that changed.

## Details

| | |
|---|---|
| Lines | 174 of 300 |
| Modules | `casioplot`, `random` |
| Run time | Not yet measured on the calculator |

## Memory notes

The program keeps two boards at most, the current one and the next one, each a list of 45 rows of four numbers. The picture itself is not stored. Heap use has not been measured on the calculator.

## Tested on

* [ ] fx-CG100 calculator (OS version: )
* [ ] Casio emulator
* [x] Desktop stand-in (`tools/casioplot.py`)

## Licence

MIT. Original work, not derived from a Casio sample program.
