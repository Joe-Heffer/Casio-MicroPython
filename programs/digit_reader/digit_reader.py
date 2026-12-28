# Digit reader: recognises handwritten digits with a tiny formula.
# Formula and KEY by Miles Cranmer; this is a port without NumPy.
# See README.md for how it works.

from math import cos, sin, pi
from casioplot import set_pixel, draw_string, show_screen, clear_screen

SCREEN_WIDTH = 384
SCREEN_HEIGHT = 192
SCALE = 2    # size of each digit pixel on screen

KEY = "+0GZe1hI-YUmra./_J&UyWxx=xq3f+2_e|#p&fw&0 &SsG-R.b%]Ho@9P"

# MNIST test images of 0 to 4: 28x28, 4 grey levels, 3 pixels a character.
DIGITS = (
    (
        "000000000000000000000000000000000000000002u00000000-G0000000lq0000"
        "001l+K000000---G00000l--y00000V-blG0000F-W3z00003+00Vm0000+002y000"
        "0F000lW000Bm00Vm0003y00Vy0000-00lz0000Fm0l+00003zV--00000V---W0000"
        "3--+000000R-z0000000Rb000000000000000000000000000000000000000000"
    ),
    (
        "0000000000000000000000000000000000000000000q00000000T00000000B0000"
        "00007W00000001q00000000i00000000F000000007W00000002q00000001u00000"
        "000U00000000BG00000003m00000001u00000000k00000000FG00000007q000000"
        "02u00000000z00000000A0000000000000000000000000000000000000000000"
    ),
    (
        "00000000000000000000000000000005la000000B--000000B-hq000007u0k0000"
        "01u0VG0000000Bq00000007u00000007z00000002+00000002+00000000-000000"
        "00lW0000000VW0000000Bu0000000Bu00000003y00000000-G002g000F--g--q00"
        "2----+L0005M-b00000000000000000000000000000000000000000000000000"
    ),
    (
        "0000000000000000000000000000000000000000f00000002-u0000002--q00000"
        "0Vb-W00000BW7+000003q0Ru00000i01-G0000B1bRq00001q---G00004F---G000"
        "01h--+G0000000lv00001001lW0007q003z0001-G00VW0007q007u0000lW0R+000"
        "03---+000006--v0000000bG0000000000000000000000000000000000000000"
    ),
    (
        "00000000000000000000000000000000000000000000000000S00G00000700A000"
        "002m01W00001u00S00001y00B00000j003m0000U002u0000BG00z00003m00k0000"
        "0u00BW0000A003q00002vLgz00000B---000000LKBm00000001z00000000l00000"
        "0007m00000002y00000000z00000000900000000000000000000000000000000"
    ),
)

CODES = ("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
         "abcdefghijklmnopqrstuvwxyz+-")


def unpack(packed):
    # Return 784 ink values from 0 to 255.
    image = bytearray(786)
    for n in range(len(packed)):
        v = CODES.index(packed[n])
        image[3 * n] = (v >> 4) * 85
        image[3 * n + 1] = (v >> 2 & 3) * 85
        image[3 * n + 2] = (v & 3) * 85
    return image


def make_weight(code, power):
    # code ** power wrapped to a signed 64-bit integer, as NumPy does.
    # Four 16-bit parts keep every number small.
    parts = [1, 0, 0, 0]
    for _ in range(power):
        carry = 0
        for n in range(4):
            carry += parts[n] * code
            parts[n] = carry & 65535
            carry >>= 16
    sign = 1
    if parts[3] >= 32768:  # negative: take the two's complement
        sign = -1
        carry = 1
        for n in range(4):
            carry += 65535 - parts[n]
            parts[n] = carry & 65535
            carry >>= 16
    value = 0.0
    for n in (3, 2, 1, 0):
        value = value * 65536 + parts[n]
    return sign * value


def slope(f, n):
    # Same as numpy.gradient along one axis of length 28.
    low = max(n - 1, 0)
    high = min(n + 1, 27)
    return (f(high) - f(low)) / (high - low)


def features(image):
    def x(r, c):
        return image[r * 28 + c]

    def down(r, c):
        return slope(lambda n: x(n, c), r)

    def right(r, c):
        return slope(lambda n: x(r, n), c)

    out = [0.0] * len(KEY)
    for r in range(28):
        for c in range(28):
            ink = x(r, c)
            if not ink:
                continue
            twist = right(r, c) - down(r, c)
            # Second derivatives times ink, indexed [a][b]
            y = ((twist, twist),
                 (slope(lambda n: down(n, c), r),
                  slope(lambda n: right(n, c), r)),
                 (slope(lambda n: down(r, n), c),
                  slope(lambda n: right(r, n), c)))
            # The short axes (length 3 and 2) of the inverse transform
            parts = []
            for b in range(2):
                for a in range(3):
                    re = im = 0.0
                    for p in range(3):
                        for q in range(2):
                            angle = 2 * pi * (a * p / 3 + b * q / 2)
                            re += y[p][q] * ink * cos(angle)
                            im += y[p][q] * ink * sin(angle)
                    parts.append((re, im))
            # The two long axes, only for the outputs that are used
            twice = 1 if c in (0, 27) else 2
            for n in range(0, len(KEY), 6):
                i, j = n // 18, n // 6 % 3
                angle = 2 * pi * (j * r / 28 + c * i / 54)
                co = twice * cos(angle)
                si = twice * sin(angle)
                for m in range(min(6, len(KEY) - n)):
                    out[n + m] += parts[m][0] * co - parts[m][1] * si
    return out


def classify(image):
    found = features(image)
    scores = []
    for digit in range(10):
        total = 0.0
        for n in range(len(KEY)):
            total += make_weight(ord(KEY[n]), 11 + digit) * found[n]
        scores.append(total)
    return scores.index(min(scores))


def main():
    clear_screen()
    width = SCREEN_WIDTH // len(DIGITS)
    top = (SCREEN_HEIGHT - 28 * SCALE) // 2 - 10
    for k in range(len(DIGITS)):
        image = unpack(DIGITS[k])
        left = k * width + (width - 28 * SCALE) // 2
        for n in range(784 * SCALE * SCALE):
            row, col = divmod(n, 28 * SCALE)
            level = 255 - image[row // SCALE * 28 + col // SCALE]
            if level < 255:
                set_pixel(left + col, top + row, (level, level, level))
        show_screen()
        guess = classify(image)
        colour = (0, 140, 0) if guess == k else (220, 0, 0)
        draw_string(left, top + 28 * SCALE + 4, "Says %d" % guess,
                    colour, "small")
        show_screen()


main()
