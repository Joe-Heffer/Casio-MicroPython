# Digit reader

Recognises handwritten digits with a tiny formula. It draws sample digits 0 to 4 from the MNIST test set, one at a time, and writes its guess under each: green if right, red if wrong.

![Screenshot](screenshots/digit_reader.png)

*Screenshot source: desktop stand-in.*

The 3 is read as an 8. The NumPy original makes the same mistake, so it is left in.

## Where it comes from

The formula and the 57-character key are from [Miles Cranmer's compact MNIST classifier](https://x.com/MilesCranmer/status/2137236204248764563), written for NumPy:

```python
from numpy import*
d=gradient
p=argmin([*b"+0GZe1hI-YUmra./_J&UyWxx=xq3f+2_e|#p&fw&0 &SsG-R.b%]Ho@9P"]**c_[11:21]@
fft.irfftn(X*d(d(X))).T[:,:3].flat[:57])
```

## How it works

1. Take second derivatives of the 28 x 28 image, which pick out edges and curves, and multiply by the image so that only inked pixels count.
2. Take an inverse Fourier transform and keep 57 of the resulting numbers.
3. Raise the 57 character codes to the powers 11 to 20, letting the results wrap round as signed 64-bit integers. This gives 57 weights for each of the ten digits.
4. Score each digit as a weighted sum. The lowest score wins.

Nothing is trained on the calculator. What was "learned" is in the key and the choice of formula.

This port writes out the derivatives and the transform by hand, working only on inked pixels and the 57 numbers needed. It builds each weight from four 16-bit parts, so it does not need large integers.

## Accuracy

Measured on a desktop computer with NumPy, over all 10,000 MNIST test images:

| Images | Correct |
|---|---|
| Original 256 grey levels | 95.11% |
| Reduced to 4 grey levels, as the samples here are | 94.76% |

For the five samples, the port's 57 numbers and its guesses match NumPy's. All 570 weights match exactly.

## Running it

* **Calculator:** copy `digit_reader.py` to the calculator (see [docs/transfer.md](../../docs/transfer.md)) and run it from the Python app.
* **Desktop:** from the repository root, run `PYTHONPATH=tools python programs/digit_reader/digit_reader.py`.

## Controls

None.

## Settings

| Constant | Default | Effect |
|---|---|---|
| `SCALE` | `2` | Screen pixels for each image pixel |

## Details

| | |
|---|---|
| Lines | 171 of 300 |
| Modules | `casioplot`, `math` |
| Run time | Not yet measured on a calculator |

## Memory notes

Memory is tight. The program passes CI's assumed 32 KB heap, but needs about 31 KB just to compile under MicroPython 1.9.4 on a desktop. Ten sample digits did not fit, so there are five. If the calculator reports a memory error, remove entries from the end of `DIGITS`.

## Tested on

* [ ] fx-CG100 calculator (OS version: )
* [ ] Casio emulator
* [x] Desktop stand-in (`tools/casioplot.py`)

## Licence

The port is under the MIT licence. The formula and key are Miles Cranmer's; this repository claims no rights over them.
