# Cellar Wisps

A small first-person maze shooter in the style of early 1990s games. Find the green door. Glowing wisps drift towards you when they see you; zap them before they sting you five times.

![The starting view of the maze](screenshots/cellar_wisps.png)

*Screenshot source: desktop stand-in (`tools/casioplot.py`). Text and colours may differ slightly on the calculator.*

![A wisp down a corridor](screenshots/emulator_wisp.png)
![A wisp close up](screenshots/emulator_wisp_close.png)
![After zapping it](screenshots/emulator_zap.png)

*Screenshot source: [third-party emulator](../../docs/development.md), with the calculator's fonts.*

## Running it

* **Calculator:** copy `cellar_wisps.py` to the calculator (see [docs/transfer.md](../../docs/transfer.md)) and run it from the Python app.
* **Desktop:** from the repository root, run `PYTHONPATH=tools python programs/cellar_wisps/cellar_wisps.py`.
* **Browser runner:** it can only show the first screen, because the runner cannot read keys.

## Controls

| Calculator | Desktop | Action |
|---|---|---|
| Up, Down | Up, Down | Move forward, back |
| Left, Right | Left, Right | Turn |
| EXE or OK | Return | Fire a bolt |
| BACK | Escape | Quit |

The game is turn based: wisps only move when you do. Press a key, wait for the screen to redraw, then press the next.

## Settings

| Constant | Default | Effect |
|---|---|---|
| `COLUMN` | `8` | Width of each ray in pixels. `16` is faster but blockier. |
| `VIEW` | `168` | Height of the 3D view |
| `FOV` | `0.66` | Width of the field of view |
| `STEP`, `TURN` | `0.5`, `pi / 12` | Distance and angle per key press |
| `HEALTH`, `BOLTS` | `5`, `12` | Stings you can take and shots you can fire |
| `LEVEL` | 16 × 12 map | The maze. Keep a solid wall all round the edge. |

## Details

| | |
|---|---|
| Lines | 258 of 300 |
| Modules | `casioplot`, `math` |
| Speed | Not yet measured on the calculator |

## Memory notes

In CI's 64-bit MicroPython 1.9.4 this program needs about 48 KB, mostly to compile the source. That is within CI's 64 KB limit and well within the roughly 1 MB [measured on a real fx-CG100](../../docs/limits.md#memory-and-speed) by a third party.

To keep memory use down, each of the 48 screen columns is stored as one integer, and only the rows that change are redrawn. The first frame paints the whole view and is the slowest.

## Tested on

* [ ] fx-CG100 calculator (OS version: )
* [ ] Casio emulator
* [x] Desktop stand-in (`tools/casioplot.py`)

## Licence

MIT. Original work, not derived from a Casio sample program or from another game's code or art.
