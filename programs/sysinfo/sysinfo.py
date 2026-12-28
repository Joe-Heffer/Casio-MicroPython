# System and module report for the Casio fx-CG100.
# Prints it and saves a copy to REPORT_FILE. See also benchmark and screen_test.
# Modules are loaded with __import__() inside try, because the point is to
# find out which ones the calculator has.
from casioplot import draw_string, show_screen
import casioplot
import math
import random

REPORT_FILE = "sysrep.txt"  # overwritten on each run; "" to save nothing
MODULES = ("array", "builtins", "cmath", "collections", "gc", "io", "machine",
           "math", "matplotlib.pyplot", "micropython", "os", "random", "struct",
           "sys", "time", "turtle", "uos", "usys", "utime")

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


def names(label, thing):
    try:
        found = [n for n in dir(thing) if not n.startswith("__")]
        out("%s (%d): %s" % (label, len(found), " ".join(sorted(found))))
    except Exception as error:
        out("%s: n/a (%s)" % (label, repr(error)))


def system_info():
    out("== System ==")
    sys = load("sys") or load("usys")
    for attr in ("implementation", "version", "platform", "byteorder",
                 "maxsize", "path"):
        show("sys." + attr, lambda: getattr(sys, attr))
    os = load("os") or load("uos")
    show("uname", lambda: os.uname())
    show("statvfs", lambda: os.statvfs("/"))
    show("cwd", lambda: os.getcwd())
    show("files here", lambda: len(os.listdir()))
    show("cpu freq", lambda: load("machine").freq())


def module_info():
    out("== Modules ==")
    for name in MODULES:
        out("%s: %s" % (name, "yes" if load(name) else "no"))
    # Desktop Python's help() would import every installed module, so skip it.
    sys = load("sys") or load("usys")
    if sys and getattr(sys.implementation, "name", "") != "cpython":
        print("help('modules') (not saved to file):")
        try:
            help("modules")
        except Exception as error:
            print("n/a (%s)" % repr(error))
    names("builtins", load("builtins"))
    names("casioplot", casioplot)
    names("math", math)
    names("random", random)


def main():
    global report
    if REPORT_FILE:
        try:
            report = open(REPORT_FILE, "w")
        except Exception as error:
            print("Cannot save report (%s)" % repr(error))
    if REPORT_FILE and report is None:
        print("No report file: read it on screen")
    out("fx-CG100 system info")
    for section in (system_info, module_info):
        try:
            section()
        except Exception as error:
            out("%s failed: %s" % (section.__name__, repr(error)))
    if report:
        report.close()
        report = None
        print("Saved to " + REPORT_FILE)
    draw_string(8, 8, "System info finished", (0, 0, 0))
    show_screen()


main()
