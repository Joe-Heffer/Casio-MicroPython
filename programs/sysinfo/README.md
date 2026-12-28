# System info

Reports which Python the calculator runs and which modules and functions it offers.

![System info](screenshots/sysinfo-desktop.png)

*Screenshot source: desktop stand-in (`tools/casioplot.py`). The report itself goes to the text screen; this is the closing message.*

## Running it

* **Calculator:** copy `sysinfo.py` to the calculator (see [docs/transfer.md](../../docs/transfer.md)) and run it from the Python app.
* **Desktop:** from the repository root, run `PYTHONPATH=tools python programs/sysinfo/sysinfo.py`.

## The report

The report is printed, and the program also tries to save it to `sysrep.txt`. **Expect to read it on the screen:** a third-party fx-CG100 emulator reports that the calculator does not let Python write files, in which case the program says `No report file`. This has not been checked on a real calculator. Scroll back to read or photograph the whole report. Where saving works, each run overwrites the file.

A line reading `n/a` means the calculator does not provide that item, which is useful to know too.

| Section | Contents |
|---|---|
| System | `sys` details, and `os` and CPU frequency where available |
| Modules | Which of a list of modules import, `help('modules')` (printed only), and the names in `builtins`, `casioplot`, `math` and `random` |

The calculator's **System** app shows the OS version (System Manager, then **Version**). Note it alongside the report.

## Controls

None.

## Settings

| Constant | Default | Effect |
|---|---|---|
| `REPORT_FILE` | `"sysrep.txt"` | Report file name; `""` saves nothing |
| `MODULES` | 19 names | Modules to try to import |

## Details

| | |
|---|---|
| Lines | 110 of 300 |
| Modules | `casioplot`, `math`, `random`; others are probed with `__import__()` and may be missing |
| Run time | Not yet measured on the calculator |

## Memory notes

The report is written line by line rather than held in memory.

## Tested on

* [ ] fx-CG100 calculator (OS version: )
* [ ] Casio emulator
* [x] Desktop stand-in (`tools/casioplot.py`)

## Licence

MIT. Original work, not derived from a Casio sample program.
