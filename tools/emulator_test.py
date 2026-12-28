"""Run casioplot programs in a separate fx-CG100 Python emulator.

Usage: python tools/emulator_test.py [--realtime] [program ...]

This is an optional local check; CI does not run it. It needs Linux and a
built copy of https://github.com/pianoplayer1224/Casio-FX-CG100-Emulator,
which has no licence, so none of it is included in this repository. Set
CG100_EMULATOR to its folder (default: ~/code/Casio-FX-CG100-Emulator).

Each program's screen, including the status bar, is saved as
emulator-output/<name>.png. input() receives blank lines. A program that
stops drawing but has not ended is taken to be waiting for a key, and is
sent BACK.

--realtime runs at the emulator's estimate of calculator speed and prints
how long each program took. Without it, programs run as fast as they can.
"""

import os
import struct
import subprocess
import sys
import tempfile
import time

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROGRAMS = os.path.join(ROOT, "programs")
OUTPUT = os.path.join(ROOT, "emulator-output")
EMULATOR = os.environ.get("CG100_EMULATOR") or os.path.expanduser(
    "~/code/Casio-FX-CG100-Emulator")
TIMEOUT = 900  # seconds
IDLE = 10  # seconds without drawing before BACK is pressed
BACK = 22  # getkey() code

# The emulator's shared screen (cg_shm_t in its cgshm.h): a header, the
# 384 x 216 RGB565 panel, then what the emulator is waiting for.
WIDTH, HEIGHT = 384, 216
MAGIC = 0x43473132
FRAME_AT = 4  # changes whenever the screen does
KEY_AT = 8  # the key held down
PIXELS_AT = 20
WAIT_AT = PIXELS_AT + WIDTH * HEIGHT * 2
SHM_SIZE = WAIT_AT + 16 + 256
WAIT_KEY = 1  # the script has ended and its drawing is being held
WAIT_REPL = 3  # the script has ended or failed, at the >>> prompt


def save_screen(data, path):
    pixels = struct.unpack_from("<%dH" % (WIDTH * HEIGHT), data, PIXELS_AT)
    image = Image.new("RGB", (WIDTH, HEIGHT))
    image.putdata([((p >> 11) * 255 // 31, (p >> 5 & 63) * 255 // 63,
                    (p & 31) * 255 // 31) for p in pixels])
    image.save(path)


def run(interpreter, name, realtime):
    """Run one program. Return an error message, or None if it passed."""
    emu = os.path.join(EMULATOR, "emu")
    with tempfile.TemporaryDirectory() as tmp:
        shm = os.path.join(tmp, "screen")
        with open(shm, "wb") as f:
            f.write(struct.pack("<I", MAGIC).ljust(SHM_SIZE, b"\0"))

        env = dict(os.environ)
        env["CG100_SHM"] = shm
        env["CG100_COSTS"] = os.path.join(emu, "costs.txt")
        env["CG100_FAST"] = "0" if realtime else "1"
        env["MICROPYPATH"] = os.path.join(emu, "lib")

        log_path = os.path.join(tmp, "log")
        start = time.monotonic()
        with open(log_path, "wb") as log:
            process = subprocess.Popen(
                [interpreter, name + ".py"],
                cwd=os.path.join(PROGRAMS, name), env=env,
                stdin=subprocess.PIPE, stdout=log, stderr=subprocess.STDOUT)
            try:
                process.stdin.write(b"\n" * 100)
                process.stdin.close()
                wait = 0
                frame, drawn = None, start
                while (process.poll() is None
                       and wait not in (WAIT_KEY, WAIT_REPL)):
                    if time.monotonic() - start > TIMEOUT:
                        return "took longer than %d seconds" % TIMEOUT
                    time.sleep(0.05)
                    with open(shm, "r+b") as f:
                        f.seek(FRAME_AT)
                        latest = f.read(4)
                        if latest != frame:
                            frame, drawn = latest, time.monotonic()
                        elif time.monotonic() - drawn > IDLE:
                            f.seek(KEY_AT)
                            f.write(struct.pack("<I", BACK))
                        f.seek(WAIT_AT)
                        wait = struct.unpack("<I", f.read(4))[0]
                seconds = time.monotonic() - start
            finally:
                process.kill()
                process.wait()

        with open(log_path, errors="replace") as f:
            output = f.read()
        with open(shm, "rb") as f:
            save_screen(f.read(), os.path.join(OUTPUT, name + ".png"))

    held = wait == WAIT_KEY
    if "Traceback" in output or (process.returncode > 0 and not held):
        return "failed\n" + output.split("\n>>>")[0][-2000:]
    if not held:
        return "ended without showing a drawing"
    if realtime:
        print("%-30s about %.1f s on the calculator" % (name, seconds))
    return None


def main(argv):
    realtime = "--realtime" in argv
    names = [a for a in argv if a != "--realtime"]
    interpreter = os.path.join(EMULATOR, "emu", "micropython", "ports",
                               "cg100", "micropython")
    if not os.access(interpreter, os.X_OK):
        print("No emulator at %s. Set CG100_EMULATOR, or see the README."
              % EMULATOR)
        return 1

    if not names:
        for name in sorted(os.listdir(PROGRAMS)):
            source = os.path.join(PROGRAMS, name, name + ".py")
            if os.path.isfile(source):
                with open(source) as f:
                    if "casioplot" in f.read():
                        names.append(name)

    os.makedirs(OUTPUT, exist_ok=True)
    failed = False
    for name in names:
        error = run(interpreter, name, realtime)
        print("%-30s %s" % (name, "FAIL: " + error if error else "ok"))
        failed = failed or error is not None
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
