# Casio-MicroPython

[![CI](https://github.com/Joe-Heffer/Casio-MicroPython/actions/workflows/ci.yml/badge.svg)](https://github.com/Joe-Heffer/Casio-MicroPython/actions/workflows/ci.yml)
[![MicroPython 1.9.4](https://img.shields.io/badge/MicroPython-1.9.4-2B2728?logo=micropython&logoColor=white)](https://github.com/micropython/micropython/releases/tag/v1.9.4)
[![Casio fx-CG100](https://img.shields.io/badge/runs%20on-Casio%20fx--CG100-0A3D91)](https://www.casio.com/intl/scientific-calculators/product.FX-CG100/)
[![Screen 384×192](https://img.shields.io/badge/screen-384%C3%97192%20px-ff69b4)](docs/limits.md)
[![Lines ≤ 300](https://img.shields.io/badge/lines%20per%20program-%E2%89%A4%20300-orange)](docs/limits.md)
[![ASCII only](https://img.shields.io/badge/charset-ASCII%20only-lightgrey)](docs/limits.md)
[![f-strings: none](https://img.shields.io/badge/f--strings-none%20allowed-red)](docs/limits.md)
[![Heap 64 KB](https://img.shields.io/badge/CI%20heap-64%20KB-yellow)](docs/ci.md)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)

MicroPython programs for the Casio fx-CG100 graphing calculator, with tools to check and run them on a laptop.

Each program is a single `.py` file of no more than 300 lines, the limit for one file in the calculator’s Python app. Graphics use Casio’s `casioplot` module. The `turtle` and `matplotlib.pyplot` modules are also available on the calculator.

## Try it in your browser

The [documentation site](https://joe-heffer.github.io/Casio-MicroPython/) has these pages and a [runner](https://joe-heffer.github.io/Casio-MicroPython/try/) that runs the programs, or your own code, on a simulated `casioplot` screen. It is not a calculator emulator.

## Programs

| Program | Description | Lines | Tested on |
|---|---|---|---|
| [benchmark](programs/benchmark/) | Measures free memory, number precision, speed and recursion depth | 161 | Desktop stand-in |
| [cellar_wisps](programs/cellar_wisps/) | First-person maze shooter: zap the wisps and find the way out | 258 | Desktop stand-in |
| [cellular_automaton](programs/cellular_automaton/) | Elementary cellular automaton (Wolfram rules 0–255), drawn row by row | 111 | Desktop stand-in |
| [digit_reader](programs/digit_reader/) | Reads handwritten digits with a tiny formula, no training needed on the calculator | 171 | Desktop stand-in |
| [game_of_life](programs/game_of_life/) | Conway’s Game of Life with a glider gun and other patterns | 174 | Desktop stand-in |
| [mandelbrot](programs/mandelbrot/) | Mandelbrot set in colour, drawn column by column | 88 | Desktop stand-in |
| [modular_forms](programs/modular_forms/) | Colour pictures of modular forms: E4, E6, Delta, j and the modular tiling | 230 | Desktop stand-in |
| [screen_test](programs/screen_test/) | Test pattern for the drawing area, text, colours and sharpness | 79 | Desktop stand-in |
| [sysinfo](programs/sysinfo/) | Reports the Python version and available modules | 110 | Desktop stand-in |

## Copying a program to the calculator

1. Connect the calculator to your computer with a USB cable.
2. On the calculator, choose **USB Flash** in the **Select Connection Mode** dialogue.
3. Copy the program’s `.py` file to the drive that appears.
4. Eject the drive before you unplug the cable.
5. Run the program from the calculator’s **Python** app.

See [docs/transfer.md](docs/transfer.md) for details and pitfalls, and [docs/limits.md](docs/limits.md) for the calculator’s limits.

## Development

See [docs/development.md](docs/development.md) to run and check programs on your computer, and [CONTRIBUTING.md](CONTRIBUTING.md) to add one.

## Licence

Original work in this repository is under the [MIT licence](LICENSE).

Any code derived from Casio’s sample programs is under the GNU General Public License (GPL) and must keep that licence. Such programs must say so in their README and in a comment at the top of the `.py` file, and the MIT licence does not apply to them.
