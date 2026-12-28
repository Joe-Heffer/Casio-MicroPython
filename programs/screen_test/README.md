# Screen test

Checks the screen: the drawing area, text sizes, colour gradients and sharpness.

![Screen test](screenshots/screen_test-desktop.png)

*Screenshot source: desktop stand-in (`tools/casioplot.py`). Compare it with what the calculator shows.*

## Running it

* **Calculator:** copy `screen_test.py` to the calculator (see [docs/transfer.md](../../docs/transfer.md)) and run it from the Python app.
* **Desktop:** from the repository root, run `PYTHONPATH=tools python programs/screen_test/screen_test.py`.

## What to look for

The program first prints the width and height that `get_pixel()` accepts, and some colours read back after drawing, which shows how much colour precision the screen keeps. These are not saved to a file.

It then draws a border at the edges of the documented 384 x 192 area, the three text sizes, red, green, blue and grey gradients, and a one-pixel checkerboard. Note any missing part of the border, or bands in the gradients.

## Controls

Press EXE at `Press EXE for screen test`.

## Settings

| Constant | Default | Effect |
|---|---|---|
| `SCREEN_WIDTH`, `SCREEN_HEIGHT` | `384`, `192` | Area the test draws |

## Details

| | |
|---|---|
| Lines | 77 of 300 |
| Modules | `casioplot` |
| Run time | Not yet measured on the calculator |

## Memory notes

No per-pixel data is stored.

## Tested on

* [ ] fx-CG100 calculator (OS version: )
* [ ] Casio emulator
* [x] Desktop stand-in (`tools/casioplot.py`)

## Licence

MIT. Original work, not derived from a Casio sample program.
