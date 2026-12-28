# Screen test for the Casio fx-CG100.
# Prints the size get_pixel() accepts and some colours read back, then draws
# a border, text sizes, colour gradients and a checkerboard.
from casioplot import set_pixel, get_pixel, draw_string, clear_screen, show_screen

SCREEN_WIDTH = 384   # documented casioplot width, where the border is drawn
SCREEN_HEIGHT = 192  # documented casioplot height, where the border is drawn


def on_screen(x, y):
    return get_pixel(x, y) is not None


def limit(horizontal):
    # Count the pixels get_pixel() accepts along one axis.
    size = 0
    while size < 1000 and on_screen(size if horizontal else 0,
                                    0 if horizontal else size):
        size += 1
    return size


def show(label, getter):
    try:
        print("%s: %s" % (label, getter()))
    except Exception as error:
        print("%s: n/a (%s)" % (label, repr(error)))


def screen_info():
    clear_screen()
    show("readable width", lambda: limit(True))
    show("readable height", lambda: limit(False))
    # Reading colours back shows how much colour precision the screen keeps.
    for colour in ((255, 0, 0), (0, 255, 0), (0, 0, 255), (1, 2, 3),
                   (127, 127, 127), (200, 100, 50)):
        def read_back():
            set_pixel(0, 0, colour)
            return get_pixel(0, 0)
        show("set %d,%d,%d read" % colour, read_back)


def screen_test():
    # Border, corner marks, then red, green, blue and grey gradients.
    clear_screen()
    right, bottom = SCREEN_WIDTH - 1, SCREEN_HEIGHT - 1
    for x in range(SCREEN_WIDTH):
        set_pixel(x, 0, (0, 0, 0))
        set_pixel(x, bottom, (0, 0, 0))
    for y in range(SCREEN_HEIGHT):
        set_pixel(0, y, (0, 0, 0))
        set_pixel(right, y, (0, 0, 0))
    draw_string(4, 4, "0,0", (0, 0, 0), "small")
    draw_string(right - 50, bottom - 16, "%d,%d" % (right, bottom),
                (0, 0, 0), "small")
    for i in range(3):
        size = ("small", "medium", "large")[i]
        draw_string(60 + i * 100, 16, size, (0, 0, 0), size)
    for row in range(4):
        mask = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1))[row]
        for x in range(256):
            colour = (x * mask[0], x * mask[1], x * mask[2])
            for y in range(48 + row * 28, 72 + row * 28):
                set_pixel(64 + x, y, colour)
        show_screen()
    # One-pixel checkerboard to check sharpness.
    for x in range(16, 48):
        for y in range(48, 80):
            if (x + y) % 2:
                set_pixel(x, y, (0, 0, 0))
    show_screen()


screen_info()
try:
    input("Press EXE for screen test")
except EOFError:
    pass
screen_test()
