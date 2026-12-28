# Memory, number and speed report for the Casio fx-CG100.
# Prints it and saves a copy to REPORT_FILE. See also sysinfo and screen_test.
# gc and the timer are loaded with __import__() because they may be missing.
from casioplot import draw_string, show_screen

REPORT_FILE = "bench.txt"  # overwritten on each run; "" to save nothing
BLOCK = 512             # bytes per block in the memory fill test
MAX_DEPTH = 1000        # where the optional recursion test stops
MEMORY_CAP = 1 << 22    # memory tests stop at 4 MB, to protect a computer
BENCH_LOOPS = 20000     # loop count for the speed test

report = None


def ask(prompt):
    try:
        return input(prompt)
    except EOFError:
        return ""


def out(text):
    print(text)
    if report:
        report.write(text + "\n")
        report.flush()


def load(name):
    try:
        return __import__(name)
    except Exception:
        return None


def show(label, getter):
    # Print one value, or why it could not be read.
    try:
        out("%s: %s" % (label, getter()))
    except Exception as error:
        out("%s: n/a (%s)" % (label, repr(error)))


def fill_heap():
    # Fill the heap with a linked list of blocks, so no big list is needed.
    head = None
    count = 0
    try:
        while count * BLOCK < MEMORY_CAP:
            head = (head, bytes(BLOCK))  # no bytearray on the fx-CG100
            count += 1
    except MemoryError:
        pass
    head = None
    return count * BLOCK


def largest_block():
    low, high = 0, MEMORY_CAP
    while high - low > 64:
        middle = (low + high) // 2
        try:
            bytes(middle)
            low = middle
        except MemoryError:
            high = middle
    return low


def memory_info():
    out("== Memory ==")
    gc = load("gc")
    collect = gc.collect if gc else lambda: None
    collect()
    show("gc.mem_free", lambda: gc.mem_free())
    show("gc.mem_alloc", lambda: gc.mem_alloc())
    show("largest block (4 MB cap)", largest_block)
    collect()
    show("fillable bytes (4 MB cap)", fill_heap)
    collect()


def number_info():
    out("== Numbers ==")
    bits = 0
    step = 1.0
    while 1.0 + step / 2 != 1.0:
        step /= 2
        bits += 1
    out("float precision: %d bits" % (bits + 1))
    show("1/3", lambda: repr(1 / 3))
    show("big float 1e300", lambda: repr(float("1e300")))
    show("2**100", lambda: 2 ** 100)
    show("complex", lambda: (1j) ** 2)


def dive(depth):
    depth[0] += 1
    if depth[0] < MAX_DEPTH:
        dive(depth)


def recursion_info():
    depth = [0]
    try:
        dive(depth)
        out("recursion depth: at least %d" % depth[0])
    except RuntimeError:
        out("recursion depth: about %d" % depth[0])


def bench():
    total = 0
    for i in range(BENCH_LOOPS):
        total += i & 7
    return total


def speed_info():
    out("== Speed ==")
    clock = load("utime") or load("time")
    if clock and hasattr(clock, "ticks_ms"):
        start = clock.ticks_ms()
        bench()
        taken = clock.ticks_diff(clock.ticks_ms(), start)
        out("%d loops: %d ms" % (BENCH_LOOPS, taken))
    else:
        ask("No timer. Get a stopwatch, press EXE")
        bench()
        print("STOP")
        out("%d loops: %s s (by hand)" % (BENCH_LOOPS, ask("Seconds? ") or "?"))


def main():
    global report
    if REPORT_FILE:
        try:
            report = open(REPORT_FILE, "w")
        except Exception as error:
            print("Cannot save report (%s)" % repr(error))
    if REPORT_FILE and report is None:
        print("No report file: read it on screen")
    out("fx-CG100 benchmark")
    # Recursion can crash some devices, so it is off unless asked for.
    deep = ask("Test recursion (may crash)? y/N ")
    for section in (memory_info, number_info, speed_info):
        try:
            section()
        except Exception as error:
            out("%s failed: %s" % (section.__name__, repr(error)))
    if deep in ("y", "Y"):
        recursion_info()
    if report:
        report.close()
        report = None
        print("Saved to " + REPORT_FILE)
    draw_string(8, 8, "Benchmark finished", (0, 0, 0))
    show_screen()


main()
