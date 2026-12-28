# Known limits of the fx-CG100

These are the limits that matter when writing programs for this repository. Where a figure is not confirmed, the table says so.

| Limit | Value | Status |
|---|---|---|
| Program length | 300 lines per file | Casio user’s guide |
| Line length | 255 characters | Casio user’s guide |
| Character set | ASCII only | Casio user’s guide |
| Python version | MicroPython 1.9.4 | Casio product page |
| `casioplot` drawing area | 384 × 192 pixels (x 0–383, y 0–191) | Casio user’s guide; not yet checked on hardware by this project |
| Full display | 384 × 216 dots | Casio product page |
| `turtle` window | x −192 to 191, y −95 to 96 | Casio user’s guide |
| Python heap (RAM) | About 1 MB | Not published by Casio; measured on an fx-CG100 by a third party, not by this project |
| Speed | Unknown | No published figure found |

`tools/check_programs.py` enforces the line count, line length, ASCII and module rules. `tools/micropython_test.py` runs each program under MicroPython 1.9.4 with a 64 KB heap, deliberately far below the measured figure.

## Screen size

Programs and the stand-in use one pair of constants, `SCREEN_WIDTH = 384` and `SCREEN_HEIGHT = 192`. Casio’s user’s guide gives the `casioplot` drawing range as x 0–383 and y 0–191. Casio’s product page gives the full display as 384 × 216 dots, so `casioplot` does not use the whole panel.

**Unverified:** this project has not yet checked the 384 × 192 figure on a real calculator. The Casio pages were read through search-engine extracts because the Casio site could not be opened directly when this was written.

## Modules

Casio’s guide lists these:

* Built-in functions
* `math`
* `random`
* `matplotlib.pyplot`
* `turtle` (a Casio version that differs from the desktop `turtle` module)
* `casioplot` (Casio’s own pixel and text drawing module)

Do not assume any other standard library module is present.

## casioplot

| Function | Purpose |
|---|---|
| `set_pixel(x, y, colour)` | Set one pixel. `colour` is an `(r, g, b)` tuple. |
| `get_pixel(x, y)` | Read one pixel’s colour. |
| `draw_string(x, y, text, colour, size)` | Draw text. `size` is `"small"`, `"medium"` or `"large"`. |
| `clear_screen()` | Clear the drawing area to white. |
| `show_screen()` | Show what has been drawn. Drawing is not visible until this is called. |
| `getkey()` | Return the code of the key pressed when it is called. |

Key codes are 10 × row + column of the key. The codes below, and `None` when no key is down, come from [gregov/fx-cg100-python](https://github.com/gregov/fx-cg100-python/blob/main/docs/python-app.md), a community source; this project has not checked them on hardware.

| Up | Down | Left | Right | OK | EXE | BACK |
|---|---|---|---|---|---|---|
| 14 | 34 | 23 | 25 | 24 | 95 | 22 |

## MicroPython 1.9.4

MicroPython 1.9.4 is older than most desktop Python and lacks some features:

* No f-strings (added in MicroPython 1.17). Use `"%d" % n` or `str(n)` instead. `tools/check_programs.py` rejects f-strings.
* No assignment expressions (`:=`), `match` statements or other newer syntax. `tools/micropython_test.py` compiles each program with the 1.9.4 compiler to catch these.
* A smaller standard library. See the module list above.

## Memory and speed

Casio publishes no heap size. The author of [a third-party emulator](https://github.com/pianoplayer1224/Casio-FX-CG100-Emulator) reports filling about 960 KB on a real fx-CG100 before `MemoryError`. The same author reports that it has no `gc` module. If `gc` is available on your calculator, you can measure free memory with:

```python
import gc
gc.collect()
print(gc.mem_free())
```

The [benchmark](../programs/benchmark/README.md) program measures this and more, and [sysinfo](../programs/sysinfo/README.md) lists the modules present.

General advice for a small device:

* Avoid building large lists, such as one entry per pixel. Draw as you go.
* Keep iteration counts low and let the user raise them.
* Call `show_screen()` every few rows or columns rather than after every pixel. Each call costs time, but calling it now and then shows progress.

## Sources

* Casio, fx-CG100 user’s guide: [Python App](https://support.casio.com/global/en/calc/manual/fx-CG100_1AUGRAPH_en/BONDSYlkjdoxxc.html)
* Casio, [fx-CG100 product page](https://www.casio.com/intl/scientific-calculators/product.FX-CG100/)
* Casio Education, [fx-CG100 ClassWiz Color Graph](https://www.casioeducation.com/graphing-calculators/fx-cg100) (MicroPython version)

These pages were read through search-engine extracts. The Casio site could not be opened directly when this guide was written, so check the figures against the pages themselves.
