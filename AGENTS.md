# Guide for AI agents

MicroPython programs for the Casio fx-CG100 calculator. Each program is one
file, `programs/<name>/<name>.py`. Everything in `tools/` and `site-src/` is
support code that never runs on the calculator.

## Commands

```sh
make setup          # once: .venv, dependencies, pre-commit hook
make check          # lint, desktop smoke test, MicroPython 1.9.4 test
make site           # documentation site (needs network on first build)
make run PROGRAM=mandelbrot
```

`make check` is what CI runs, apart from the site build. It must pass before a
change is finished. `make micropython` needs git and a C compiler, and clones
MicroPython on first use.

Set `CASIOPLOT_HEADLESS=1` when running a program without a display, and
`CASIOPLOT_SAVE=out.png` to keep the final screen so you can look at it.

## Rules for programs

These differ from normal Python. Full list: [CONTRIBUTING.md](CONTRIBUTING.md)
and [docs/limits.md](docs/limits.md).

- MicroPython 1.9.4: no f-strings, keep `%` formatting.
- At most 300 lines, 255 characters per line, ASCII only.
- Import only `casioplot`, `math`, `random`, `turtle`, `matplotlib.pyplot`.
- Pass `int` coordinates and colours to `casioplot`; finish with `show_screen()`.
- Memory is small (CI assumes a 32 KB heap): draw as you go.
- British English in comments, documentation and on-screen text.

## Adding a program

1. `programs/<name>/<name>.py`.
2. `programs/<name>/README.md` from `docs/program-readme-template.md`.
3. At least one image in `programs/<name>/screenshots/`.
4. A row in the Programs table in `README.md`.
5. An entry under `Programs` in `mkdocs.yml`.

## Honesty about testing

Passing CI does not show that a program works on a real calculator. Only tick
"Tested on" for the calculator or emulator if a person has actually done so.
