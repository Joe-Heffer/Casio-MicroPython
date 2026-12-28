# Development

You need Python 3.10 or later. On Linux or macOS, `make setup` then `make check` does everything below; the commands also work by hand.

```sh
pip install -r requirements-dev.txt

# Run a program in a window on your computer
PYTHONPATH=tools python programs/mandelbrot/mandelbrot.py

# Run the same checks as CI
python tools/check_programs.py
python -m compileall -q programs tools
python tools/smoke_test.py

# Run the programs under MicroPython 1.9.4 (Linux or macOS; needs git, make and a C compiler)
sh tools/build_micropython.sh
python tools/micropython_test.py
```

On Windows PowerShell, set the path with `$env:PYTHONPATH = "tools"` first.

`tools/casioplot.py` is a small stand-in for Casio’s `casioplot` module, built on Pillow. It opens a tkinter window when one is available and runs headless otherwise, for example in CI. Set `CASIOPLOT_SAVE=out.png` to save the final screen, and `CASIOPLOT_WAIT=1` to keep the window open when the program ends. It only approximates the calculator: text uses Pillow’s font, and speed bears no relation to the real device. Always test on the emulator or the calculator before you share a program.

If you want a fuller desktop emulation with a calculator frame, see [uniwix/casioplot](https://github.com/uniwix/casioplot) (`pip install casioplot`). It needs tkinter and a display, so this repository does not use it in CI.

See [What CI checks](ci.md) for what these tests catch and what they miss.

## Documentation site

To build or preview the [site](https://joe-heffer.github.io/Casio-MicroPython/) on your computer:

```sh
pip install -r requirements-docs.txt
python tools/build_site.py --serve
```

## Repository layout

```
programs/<name>/        one folder per program
    <name>.py           the program (copy this to the calculator)
    README.md           description, controls, settings, memory notes
    screenshots/        at least one screenshot
tools/
    casioplot.py        desktop stand-in for the casioplot module
    check_programs.py   300-line limit, layout and import check
    smoke_test.py       runs each casioplot program headless
    build_micropython.sh builds MicroPython 1.9.4 (the calculator's version)
    micropython_test.py compiles and runs each program under MicroPython 1.9.4
    micropython/        strict casioplot stand-in used by micropython_test.py
    build_site.py       builds the documentation site and browser runner
site-src/               the runner page and its scripts
docs/
    transfer.md         copying programs to the calculator
    limits.md           memory, speed, screen and module limits
    development.md      running and checking programs on a computer
    ci.md               what CI checks
    program-readme-template.md
```

## Related projects

* [eanutt1272v2/fx-cg100-sci-library](https://github.com/eanutt1272v2/fx-cg100-sci-library): an open-source MicroPython library for the fx-CG100, with fractal and hydrogen orbital scripts.
* [uniwix/casioplot](https://github.com/uniwix/casioplot): desktop emulation of `casioplot` with a tkinter window.
