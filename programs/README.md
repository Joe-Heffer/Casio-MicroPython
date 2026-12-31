# Programs

Each program is a single `.py` file that you copy to the calculator. All of them use `casioplot`. None has yet been recorded as tested on a calculator or Casio's emulator.

## Cellar Wisps

A small first-person maze shooter. Find the green door, and zap the glowing wisps before they sting you five times. Move and turn with the arrow keys, fire with EXE or OK and quit with BACK. It is turn based, so the wisps only move when you do. The browser runner can only show the first screen, because it cannot read keys.

![The maze in Cellar Wisps](cellar_wisps/screenshots/cellar_wisps.png)

![A wisp down a corridor, in a third-party emulator](cellar_wisps/screenshots/emulator_wisp.png)

[Details and controls](cellar_wisps/README.md)

## Cellular automaton

Draws one of Wolfram's 256 elementary cellular automata, row by row. The default, Rule 30, grows a chaotic triangle from a single live cell. It asks for a rule number when it starts; you can change the cell size and the starting row in the file.

![Rule 30](cellular_automaton/screenshots/cellular_automaton-desktop.png)

[Details and settings](cellular_automaton/README.md)

## Digit reader

Reads handwritten digits with a tiny formula by Miles Cranmer, with no training on the calculator. It draws five sample digits from the MNIST test set and writes its guess under each, green if right and red if wrong. It gets four of the five right. Memory is tight, so see its notes before you add samples.

![Five digits and the guesses](digit_reader/screenshots/digit_reader.png)

[Details and accuracy](digit_reader/README.md)

## Game of Life

Conway's Game of Life on a board whose edges wrap round. It starts with random cells, and Up switches to a glider gun and other patterns. Pause with EXE or OK and step with the right arrow. The browser runner only shows the first board, because it cannot read keys.

![The glider gun](game_of_life/screenshots/game_of_life-desktop.png)

[Details and controls](game_of_life/README.md)

## Mandelbrot

Draws the Mandelbrot set in colour across the whole `casioplot` screen, column by column. You can change the region and the number of iterations to zoom in.

![The Mandelbrot set](mandelbrot/screenshots/mandelbrot-desktop.png)

[Details and settings](mandelbrot/README.md)

## Modular forms

Draws the modular forms E4, E6 and Delta, the j-function or the tiling they share, on the half-plane or in a disc. It asks which you want, then draws in blocks and sharpens.

![Delta on the Poincare disc](modular_forms/screenshots/disc.png)

[Details and settings](modular_forms/README.md) and [the mathematics](../docs/modular-forms.md)

## Diagnostics

Three programs gather technical information about the calculator. They are separate so that each fits in a small heap.

| Program | What it tells you | Tries to save to |
|---|---|---|
| [sysinfo](sysinfo/README.md) | Python version, modules and functions available | `sysrep.txt` |
| [benchmark](benchmark/README.md) | Free memory, number precision, speed, recursion depth | `bench.txt` |
| [screen_test](screen_test/README.md) | Drawing area, text sizes, colours and sharpness | Not saved |

![Screen test](screen_test/screenshots/screen_test-desktop.png)
