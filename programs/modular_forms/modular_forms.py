# Modular forms in colour for the Casio fx-CG100
# Draws E4, E6, Delta, j or the tiling of the upper half-plane.
# Licence: MIT (see LICENSE at the top of the repository)

from casioplot import set_pixel, draw_string, clear_screen, show_screen
import math

# ---- Settings: edit these ----

# Choices used when you just press EXE at each question.
FORM = 3    # 1 E4, 2 E6, 3 Delta, 4 j, 5 tiles
VIEW = 2    # 1 half-plane, 2 Poincare disc, 3 q-disc
STYLE = 1   # 1 phase, 2 invariant height

# Block sizes in pixels, coarse first. Use (4, 2) for a quicker picture.
PASSES = (4, 2, 1)

# Width of the half-plane view (real axis). The height is half of this.
PLANE_WIDTH = 3.0

# casioplot drawing area in pixels (0..383 by 0..191).
SCREEN_WIDTH = 384
SCREEN_HEIGHT = 192

# ---- Forms ----

# Name, weight, and the range of heights shown by the invariant style.
FORMS = (
    ("E4", 4, -3.0, 4.0),
    ("E6", 6, -3.0, 5.0),
    ("Delta", 12, -11.0, -6.0),
    ("j", 0, 0.0, 12.0),
    ("Tiles", 0, 0.0, 1.0),
)
VIEWS = ("Half-plane", "Disc", "q-disc")

# Fourier coefficients. Four or five terms are plenty, because every point
# is first moved to where |q| is less than 0.005.
E4 = (17520.0, 6720.0, 2160.0, 240.0, 1.0)
E6 = (-532728.0, -122976.0, -16632.0, -504.0, 1.0)
DELTA = (4830.0, -1472.0, 252.0, -24.0, 1.0)  # Delta divided by q

TWO_PI = 2.0 * math.pi

# Hues for the phase, and a ramp from dark to light for the height.
HUES = ((255, 0, 0), (255, 128, 0), (255, 255, 0), (128, 255, 0),
        (0, 255, 0), (0, 255, 128), (0, 255, 255), (0, 128, 255),
        (0, 0, 255), (128, 0, 255), (255, 0, 255), (255, 0, 128))
HEAT = ((0, 0, 32), (48, 0, 112), (144, 0, 128), (224, 48, 64),
        (255, 144, 0), (255, 224, 64), (255, 255, 224))


def series(coefficients, qr, qi):
    """Return (log of size, angle) of a polynomial in q = qr + i*qi."""
    re = 0.0
    im = 0.0
    for c in coefficients:
        re, im = re * qr - im * qi + c, re * qi + im * qr
    size = re * re + im * im
    return 0.5 * math.log(max(size, 1e-30)), math.atan2(im, re)


def evaluate(form, x, y):
    """Evaluate a form at tau = x + iy, with y > 0.

    Return (a, b, c). For the tiles, a is the side of the triangle and b the
    number of inversions. Otherwise a is log|f|, b is the angle of f, and c
    is log(y^(k/2) |f|), which the whole modular group leaves unchanged.
    """
    weight = FORMS[form][1]
    log_factor = 0.0
    angle = 0.0
    inversions = 0
    # Move tau into the fundamental domain with tau+1 and -1/tau, keeping
    # track of the factor tau^-k that each inversion brings in.
    for n in range(40):
        x -= math.floor(x + 0.5)
        r2 = x * x + y * y
        if r2 >= 1.0:
            break
        if weight:
            log_factor -= 0.5 * weight * math.log(r2)
            angle -= weight * math.atan2(y, x)
        x, y = -x / r2, y / r2
        inversions += 1
    if form == 4:
        return x > 0, inversions, 0.0
    q = math.exp(-TWO_PI * y)
    qr = q * math.cos(TWO_PI * x)
    qi = q * math.sin(TWO_PI * x)
    if form == 0:
        size, turn = series(E4, qr, qi)
    elif form == 1:
        size, turn = series(E6, qr, qi)
    else:
        size, turn = series(DELTA, qr, qi)
        # The leading q is added as a logarithm, so it cannot underflow.
        size -= TWO_PI * y
        turn += TWO_PI * x
    if form == 3:  # j = E4^3 / Delta
        size4, turn4 = series(E4, qr, qi)
        size = 3.0 * size4 - size
        turn = 3.0 * turn4 - turn
    height = size + 0.5 * weight * math.log(y)
    return size + log_factor, turn + angle, height


def phase_colour(size, angle):
    """Hue shows the angle. Each band of brightness doubles |f|."""
    hue = HUES[int(math.floor(angle * len(HUES) / TWO_PI + 0.5)) % len(HUES)]
    band = size / math.log(2.0)
    shade = 0.45 + 0.55 * (band - math.floor(band))
    return (int(hue[0] * shade), int(hue[1] * shade), int(hue[2] * shade))


def heat_colour(t):
    """Blend along the HEAT ramp for t from 0 to 1."""
    t = min(max(t, 0.0), 0.999) * (len(HEAT) - 1)
    i = int(t)
    t -= i
    a = HEAT[i]
    b = HEAT[i + 1]
    return (int(a[0] + (b[0] - a[0]) * t), int(a[1] + (b[1] - a[1]) * t),
            int(a[2] + (b[2] - a[2]) * t))


def tile_colour(right, inversions):
    """Alternate light and dark triangles, tinted by depth."""
    tint = HUES[(inversions * 5 + 7) % len(HUES)]
    if right:
        return (160 + tint[0] * 3 // 8, 160 + tint[1] * 3 // 8,
                160 + tint[2] * 3 // 8)
    return (tint[0] * 3 // 8, tint[1] * 3 // 8, tint[2] * 3 // 8)


def to_tau(view, px, py):
    """Return tau for a pixel as (x, y), or None outside a disc."""
    across = px + 0.5 - SCREEN_WIDTH / 2
    if view == 0:
        scale = PLANE_WIDTH / SCREEN_WIDTH
        return across * scale, (SCREEN_HEIGHT - py - 0.5) * scale
    radius = SCREEN_HEIGHT / 2
    u = (radius - py - 0.5) / radius
    v = across / radius
    r2 = u * u + v * v
    if r2 >= 0.998:
        return None
    if view == 1:  # Cayley map: tau = i at the centre, infinity at the top
        d = (1.0 - u) * (1.0 - u) + v * v
        return 2.0 * v / d, (1.0 - r2) / d
    # q-disc: q = exp(2 pi i tau), with positive real q pointing up
    return math.atan2(v, u) / TWO_PI, -0.5 * math.log(r2) / TWO_PI


def fill(px, py, size, colour):
    for x in range(px, px + size):
        for y in range(py, min(py + size, SCREEN_HEIGHT)):
            set_pixel(x, y, colour)


def draw(form, view, style):
    clear_screen()
    low, high = FORMS[form][2:4]
    previous = 0
    for size in PASSES:
        # Only the left half is worked out. The coefficients are real, so the
        # right half is its mirror image with the angle reversed.
        for px in range(0, SCREEN_WIDTH // 2, size):
            for py in range(0, SCREEN_HEIGHT, size):
                if previous and px % previous == 0 and py % previous == 0:
                    continue  # already the right colour
                tau = to_tau(view, px, py)
                if tau is None:  # outside the disc: white out coarse blocks
                    left = right = (255, 255, 255)
                else:
                    a, b, c = evaluate(form, tau[0], tau[1])
                if tau is None:
                    pass
                elif form == 4:
                    left = tile_colour(a, b)
                    right = tile_colour(not a, b)
                elif style == 1:
                    left = right = heat_colour((c - low) / (high - low))
                else:
                    left = phase_colour(a, b)
                    right = phase_colour(a, -b)
                fill(px, py, size, left)
                fill(SCREEN_WIDTH - px - size, py, size, right)
            if px % 16 == 0:
                show_screen()
        previous = size
        show_screen()


def label(x, y, text):
    """Write text on a white box."""
    for px in range(x, x + 8 * len(text) + 2):
        for py in range(y, y + 12):
            set_pixel(px, py, (255, 255, 255))
    draw_string(x + 1, y, text, (0, 0, 0), "small")


def ask(prompt, default, count):
    """Ask for a number from 1 to count. Return it counting from 0."""
    try:
        number = int(input("%s [%d]: " % (prompt, default)))
    except (ValueError, EOFError):
        number = default
    if not 1 <= number <= count:
        number = default
    return number - 1


def main():
    print("1 E4 2 E6 3 Delta")
    print("4 j 5 tiles")
    form = ask("Form", FORM, len(FORMS))
    print("1 plane 2 disc 3 q-disc")
    view = ask("View", VIEW, len(VIEWS))
    style = 0
    if form != 4:
        print("1 phase 2 height")
        style = ask("Style", STYLE, 2)
    draw(form, view, style)
    label(2, 2, FORMS[form][0])
    label(2, 16, VIEWS[view])
    show_screen()


main()
