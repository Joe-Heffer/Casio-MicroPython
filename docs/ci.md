# What CI checks

Pull requests and pushes to `main` run these checks on GitHub Actions. A lint job also runs the [pre-commit](https://pre-commit.com/) hooks (whitespace, YAML, ruff, actionlint and the first check below).

1. **Limits and layout** (`tools/check_programs.py`): 300 lines, 255 characters per line, ASCII only, no f-strings, imports only from `casioplot`, `math`, `random`, `turtle` and `matplotlib.pyplot`, and a listing in the [README](../README.md) and `mkdocs.yml`.
2. **Desktop smoke test** (`tools/smoke_test.py`) on Python 3.11 and 3.15: each `casioplot` program runs to the end with the Pillow stand-in, and the final screen is uploaded as a build artefact so you can look at it.
3. **MicroPython 1.9.4** (`tools/micropython_test.py`): CI builds the same MicroPython version as the calculator from source. Every program must compile with its `mpy-cross` compiler. Each `casioplot` program then runs to the end in that interpreter with a 64 KB heap and a strict `casioplot` stand-in, which rejects:
    * non-integer coordinates
    * colours that are not three integers from 0 to 255
    * text sizes other than `"small"`, `"medium"` and `"large"`, and text that is not printable ASCII
    * programs that draw nothing, never call `show_screen()`, or draw after their last `show_screen()` call

`input()` receives blank lines, so prompts take their defaults.

A program that passes all three is very likely to run on the calculator, but CI cannot prove it. It cannot check:

* Casio’s own changes to MicroPython, if any.
* The real heap size. Casio does not publish it, so 64 KB is a cautious assumption (see [limits](limits.md)). Set `MICROPYTHON_HEAP=32k` to try other sizes locally.
* Speed. A program that finishes in a second in CI may take minutes on the calculator.
* What the screen looks like. Text size and position are approximate.
* `turtle` and `matplotlib.pyplot` programs, which are compiled but not run.
* `get_pixel()` in the MicroPython test, which always returns white there.

So test on the calculator or Casio’s emulator before you tick “Tested on” in a program’s README.
