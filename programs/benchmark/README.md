# Benchmark

Measures free memory, number precision and speed, and optionally how deep recursion can go.

![Benchmark](screenshots/benchmark-desktop.png)

*Screenshot source: desktop stand-in (`tools/casioplot.py`). The report itself goes to the text screen; this is the closing message.*

## Running it

* **Calculator:** copy `benchmark.py` to the calculator (see [docs/transfer.md](../../docs/transfer.md)) and run it from the Python app.
* **Desktop:** from the repository root, run `PYTHONPATH=tools python programs/benchmark/benchmark.py`.

## The report

The report is printed, and the program also tries to save it to `bench.txt`. **Expect to read it on the screen:** a third-party fx-CG100 emulator reports that the calculator does not let Python write files, in which case the program says `No report file`. This has not been checked on a real calculator. Scroll back to read or photograph the whole report. Where saving works, each run overwrites the file.

A line reading `n/a` means the calculator does not provide that item, which is useful to know too.

| Section | Contents |
|---|---|
| Memory | `gc` figures, the largest single block and the total that can be filled, with this program loaded |
| Numbers | Float precision, large integers, complex numbers |
| Speed | Time for a fixed loop, using a timer if there is one, otherwise your stopwatch |
| Recursion | Depth before an error (only if you answer `y`) |

## Controls

| Prompt | Answer |
|---|---|
| `Test recursion (may crash)? y/N` | EXE to skip. `y` runs it; this might crash the Python app or the calculator, so back up first. |
| `No timer...` and `Seconds?` | Only without a timer: time the loop by hand until `STOP` appears. |

## Settings

| Constant | Default | Effect |
|---|---|---|
| `REPORT_FILE` | `"bench.txt"` | Report file name; `""` saves nothing |
| `BLOCK` | `512` | Block size for the memory fill test |
| `MEMORY_CAP` | 4 MB | Where the memory tests stop |
| `MAX_DEPTH` | `1000` | Where the recursion test stops |
| `BENCH_LOOPS` | `20000` | Loop count for the speed test |

## Details

| | |
|---|---|
| Lines | 161 of 300 |
| Modules | `casioplot`; `gc` and a timer are probed with `__import__()` and may be missing |
| Run time | Not yet measured on the calculator |

## Memory notes

The memory tests fill the heap on purpose and free it afterwards.

## Tested on

* [ ] fx-CG100 calculator (OS version: )
* [ ] Casio emulator
* [x] Desktop stand-in (`tools/casioplot.py`)

## Licence

MIT. Original work, not derived from a Casio sample program.
