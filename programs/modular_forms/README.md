# Modular forms

Draws pictures of modular forms: functions on the upper half of the complex plane with an enormous amount of symmetry. Choose a function, a view and a colouring. [Seeing modular forms](../../docs/modular-forms.md) explains what the pictures show.

![The discriminant Delta on the Poincare disc](screenshots/disc.png)

*Screenshot source: desktop stand-in (`tools/casioplot.py`). Text and colours may differ slightly on the calculator.*

## Running it

* **Calculator:** copy `modular_forms.py` to the calculator (see [docs/transfer.md](../../docs/transfer.md)) and run it from the Python app.
* **Desktop:** from the repository root, run `PYTHONPATH=tools python programs/modular_forms/modular_forms.py`. Add `CASIOPLOT_WAIT=1` to keep the window open.

## Controls

The program asks three questions. Type a number and press EXE, or press EXE alone for the default.

| Question | Answers | Default |
|---|---|---|
| Form | 1 E4, 2 E6, 3 Delta, 4 j, 5 tiles | 3 |
| View | 1 half-plane, 2 Poincare disc, 3 q-disc | 2 |
| Style | 1 phase, 2 invariant height (not asked for tiles) | 1 |

The picture appears in blocks and then sharpens. Stop the program with the AC key when it is sharp enough for you.

## Settings

| Constant | Default | Effect |
|---|---|---|
| `FORM`, `VIEW`, `STYLE` | `3`, `2`, `1` | Default answers to the questions |
| `PASSES` | `(4, 2, 1)` | Block sizes, coarse first. `(4, 2)` stops early. |
| `PLANE_WIDTH` | `3.0` | Width of the half-plane view along the real axis |
| `SCREEN_WIDTH`, `SCREEN_HEIGHT` | `384`, `192` | `casioplot` drawing area |

Each entry in `PASSES` should divide the one before it.

## Details

| | |
|---|---|
| Lines | 230 of 300 |
| Modules | `casioplot`, `math` |
| Arithmetic | Floats, no `complex` type |
| Run time | Not yet measured on the calculator. Expect several minutes for the finest pass. |

On a desktop computer the values agree with a direct sum of 400 terms of the q-series to within about 4 parts in a million, at 2,000 random points with imaginary part from 0.12 to 1.5. The calculator’s floating point precision may differ.

## Memory notes

The program stores no per-pixel data. It keeps a few short tables of coefficients and colours, and draws each point as soon as it has worked it out.

## Tested on

* [ ] fx-CG100 calculator (OS version: )
* [ ] Casio emulator
* [x] Desktop stand-in (`tools/casioplot.py`)

## Licence

MIT. Original work, not derived from a Casio sample program.
