# casioplot for the web runner. Checks arguments as strictly as CI does
# (tools/micropython/casioplot.py) and draws through JavaScript.
import _screen

_SIZES = ("small", "medium", "large")


def _int(name, value):
    if type(value) is not int:
        raise TypeError("%s must be an int, not %s" % (name, type(value).__name__))


def _colour(colour):
    if type(colour) not in (tuple, list) or len(colour) != 3:
        raise TypeError("colour must be an (r, g, b) tuple, not %r" % (colour,))
    for part in colour:
        _int("colour component", part)
        if part < 0 or part > 255:
            raise ValueError("colour component %d is outside 0..255" % part)


def set_pixel(x, y, color=(0, 0, 0)):
    _int("x", x)
    _int("y", y)
    _colour(color)
    _screen.set_pixel(x, y, color[0], color[1], color[2])


def get_pixel(x, y):
    _int("x", x)
    _int("y", y)
    packed = _screen.get_pixel(x, y)
    if packed < 0:
        return None
    return (packed >> 16, (packed >> 8) & 255, packed & 255)


def draw_string(x, y, text, color=(0, 0, 0), size="medium"):
    _int("x", x)
    _int("y", y)
    if type(text) is not str:
        raise TypeError("text must be a str, not %s" % type(text).__name__)
    for ch in text:
        if ord(ch) > 126 or ord(ch) < 32:
            raise ValueError("text must be printable ASCII: %r" % text)
    _colour(color)
    if size not in _SIZES:
        raise ValueError("size must be 'small', 'medium' or 'large'")
    _screen.draw_string(x, y, text, color[0], color[1], color[2], size)


def clear_screen():
    _screen.clear()


def getkey():
    # The runner cannot read keys while a program runs, so report BACK (22).
    return 22


def show_screen():
    _screen.show()
