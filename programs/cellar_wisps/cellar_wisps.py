# Cellar Wisps: a small first-person maze shooter for the fx-CG100.
# Find the green door. Wisps drift towards you; zap them before they sting.
#
# Keys: Up/Down move, Left/Right turn, EXE or OK fire, BACK quit.
# The game is turn based: the wisps only move when you do.
#
# Memory is tight, so comments are used instead of docstrings and each
# screen column is remembered as one small integer.

from math import cos, sin, pi
from casioplot import set_pixel, draw_string, show_screen, getkey

SCREEN_WIDTH = 384
SCREEN_HEIGHT = 192

# Settings
COLUMN = 8       # pixels per ray; 16 is faster but blockier
VIEW = 168       # height of the 3D view; the status line is underneath
FOV = 0.66       # half-width of the view at distance 1
STEP = 0.5       # distance per key press
TURN = pi / 12   # angle per key press
HEALTH = 5       # stings you can take
BOLTS = 12       # shots you can fire

COLUMNS = SCREEN_WIDTH // COLUMN
MIDDLE = VIEW // 2

# '#' stone, '=' brick, 'X' the way out, 'w' a wisp, '.' floor.
# Keep a solid wall all round the edge.
LEVEL = (
    "################",
    "#....#.....#...#",
    "#....#..w..#.w.#",
    "#..........#...#",
    "##.###..####...#",
    "#....=.........#",
    "#.w..=...==.####",
    "#....=...=.....#",
    "###.==...=..w..#",
    "#........=.....X",
    "#...w....#.....#",
    "################",
)
KINDS = "#=X"
BASE = ((150, 150, 160), (170, 80, 60), (40, 200, 80))


def make_shades():
    # 8 brightness levels for each wall kind, facing either way.
    shades = []
    for colour in BASE:
        for side in (1.0, 0.75):
            for level in range(8):
                light = side * (level + 2) / 9
                shades.append(tuple([int(c * light) for c in colour]))
    return shades


SHADES = make_shades()
CEILING = (40, 40, 56)
FLOOR = (96, 80, 64)
GLOW = (150, 240, 255)
CORE = (255, 255, 255)
INK = (0, 0, 0)

# A column is packed as: wall half-height, wisp glow half-height, wisp core
# half-height (7 bits each), then the wall's index in SHADES.
new = [0] * COLUMNS
old = [-1] * COLUMNS    # -1: nothing drawn yet
depth = [0] * COLUMNS   # distance to what each column shows, in hundredths


def open_at(x, y):
    return LEVEL[int(y)][int(x)] not in KINDS


def cast(px, py, dx, dy):
    # Return (distance, shade index without brightness) for one ray.
    x, y = int(px), int(py)
    delta_x = abs(1 / dx) if dx else 1e9
    delta_y = abs(1 / dy) if dy else 1e9
    next_x = (x + 1 - px if dx > 0 else px - x) * delta_x
    next_y = (y + 1 - py if dy > 0 else py - y) * delta_y
    while True:
        if next_x < next_y:
            dist, side = next_x, 0
            next_x += delta_x
            x += 1 if dx > 0 else -1
        else:
            dist, side = next_y, 1
            next_y += delta_y
            y += 1 if dy > 0 else -1
        kind = KINDS.find(LEVEL[y][x])
        if kind >= 0:
            return max(dist, 0.1), kind * 16 + side * 8


def render(px, py, angle, wisps):
    # Fill new[] and depth[].
    fx, fy = cos(angle), sin(angle)
    for i in range(COLUMNS):
        offset = FOV * ((2 * i + 1) / COLUMNS - 1)
        dist, shade = cast(px, py, fx - fy * offset, fy + fx * offset)
        half = min(MIDDLE, int(MIDDLE / dist))
        level = int(8 / (1 + dist * 0.18))
        new[i] = half | (shade + min(7, level)) << 21
        depth[i] = int(dist * 100)

    for wisp in wisps:
        dx, dy = wisp[0] - px, wisp[1] - py
        ahead = dx * fx + dy * fy
        if ahead < 0.2:
            continue
        centre = (1 + (dy * fx - dx * fy) / ahead / FOV) * COLUMNS / 2
        radius = COLUMNS * 0.2 / ahead / FOV
        for i in range(COLUMNS):
            across = (i + 0.5 - centre) / radius
            if -1 < across < 1 and ahead * 100 < depth[i]:
                half = min(MIDDLE, int(VIEW / 4 / ahead * (1 - across * across) ** 0.5))
                core = half // 2 if -0.4 < across < 0.4 else 0
                new[i] = new[i] & ~(0x3FFF << 7) | half << 7 | core << 14
                depth[i] = int(ahead * 100)


def colour_at(column, y):
    if column < 0:
        return CORE
    away = y - MIDDLE if y >= MIDDLE else MIDDLE - 1 - y
    if away < column >> 14 & 127:
        return CORE
    if away < column >> 7 & 127:
        return GLOW
    if away < column & 127:
        return SHADES[column >> 21]
    return CEILING if y < MIDDLE else FLOOR


def paint(i):
    # Draw column i, touching only the rows whose colour has changed.
    before, after = old[i], new[i]
    if before == after:
        return
    rows = [0, VIEW]
    for column in (before, after):
        if column >= 0:
            for shift in (0, 7, 14):
                half = column >> shift & 127
                rows.append(MIDDLE - half)
                rows.append(MIDDLE + half)
    rows.sort()
    for k in range(len(rows) - 1):
        y, end = rows[k], rows[k + 1]
        colour = colour_at(after, y)
        if end > y and (before < 0 or colour_at(before, y) != colour):
            for row in range(y, end):
                for x in range(i * COLUMN, (i + 1) * COLUMN):
                    set_pixel(x, row, colour)
    old[i] = after


def crosshair(erase):
    for d in range(-3, 4):
        for x, y in ((SCREEN_WIDTH // 2 + d, MIDDLE), (SCREEN_WIDTH // 2, MIDDLE + d)):
            set_pixel(x, y, colour_at(old[x // COLUMN], y) if erase else INK)


def status(text):
    for y in range(VIEW + 4, VIEW + 20):
        for x in range(272):
            set_pixel(x, y, CORE)
    draw_string(4, VIEW + 4, text, INK, "small")


def move_wisps(px, py, wisps):
    # Wisps that can see you come closer. Return the number that sting.
    stings = 0
    for wisp in wisps:
        dx, dy = px - wisp[0], py - wisp[1]
        dist = (dx * dx + dy * dy) ** 0.5
        if dist < 0.9:
            stings += 1
        elif dist < 6 and cast(wisp[0], wisp[1], dx, dy)[0] >= 1:
            x = wisp[0] + 0.3 * dx / dist
            y = wisp[1] + 0.3 * dy / dist
            if open_at(x, y):
                wisp[0], wisp[1] = x, y
    return stings


def fire(px, py, angle, wisps):
    # Remove the nearest wisp in the crosshair. Return True on a hit.
    fx, fy = cos(angle), sin(angle)
    wall = cast(px, py, fx, fy)[0]
    best = None
    for wisp in wisps:
        dx, dy = wisp[0] - px, wisp[1] - py
        ahead = dx * fx + dy * fy
        if 0.2 < ahead < wall and abs(dy * fx - dx * fy) <= 0.4:
            wall, best = ahead, wisp
    if best:
        wisps.remove(best)
    return best is not None


def main():
    px, py, angle = 2.5, 2.5, 0.0
    health, bolts = HEALTH, BOLTS
    wisps = [[x + 0.5, y + 0.5] for y, row in enumerate(LEVEL)
             for x, cell in enumerate(row) if cell == "w"]
    draw_string(280, VIEW + 4, "BACK: quit", INK, "small")
    message = "Find the green door"
    result = None
    while True:
        render(px, py, angle, wisps)
        crosshair(True)
        for i in range(COLUMNS):
            paint(i)
        crosshair(False)
        status("Health %d  Bolts %d  Wisps %d  %s"
               % (health, bolts, len(wisps), message))
        show_screen()
        if result:
            break

        key = getkey()
        while key not in (14, 34, 23, 25, 24, 95, 22):
            key = getkey()
        message = ""
        if key == 22:  # BACK
            result = "You left the cellar."
            continue
        if key == 23:  # Left
            angle -= TURN
        elif key == 25:  # Right
            angle += TURN
        elif key == 14 or key == 34:  # Up, Down
            step = STEP if key == 14 else -STEP
            x = px + cos(angle) * step
            y = py + sin(angle) * step
            if LEVEL[int(y)][int(x)] == "X":
                result = "You escaped!"
            if open_at(x, py):
                px = x
            if open_at(px, y):
                py = y
        elif bolts:  # OK or EXE
            bolts -= 1
            message = "Zap!" if fire(px, py, angle, wisps) else "Missed"

        health = max(0, health - move_wisps(px, py, wisps))
        if not health:
            result = "The wisps got you."

    draw_string(60, MIDDLE - 30, result, CORE, "large")
    show_screen()


main()
