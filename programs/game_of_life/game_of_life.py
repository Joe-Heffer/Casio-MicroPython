# Conway's Game of Life for the Casio fx-CG100
# Keys: EXE or OK pause, Right step, Up next pattern, BACK quit.
# Licence: MIT (see LICENSE at the top of the repository)

from casioplot import set_pixel, draw_string, clear_screen, show_screen, getkey
import random

# ---- Settings: edit these ----

# Pattern to start with: 0 random, 1 glider gun, 2 R-pentomino, 3 glider.
START = 0

# Chance that a cell starts alive in the random pattern (0.0 to 1.0).
DENSITY = 0.3

# Colours of live cells and of the status line.
ALIVE = (0, 112, 48)
TEXT = (0, 0, 0)

# ---- Board ----

# casioplot drawing area in pixels (0..383 by 0..191).
SCREEN_WIDTH = 384
SCREEN_HEIGHT = 192

CELL_SIZE = 4       # pixels per cell, including a 1 pixel gap
STATUS_HEIGHT = 12  # strip at the bottom for text

# Each row of cells is stored as a few whole numbers, one bit per cell.
# This saves memory, and a whole group of cells is updated at once.
BITS = 24
MASK = (1 << BITS) - 1
WORDS = SCREEN_WIDTH // CELL_SIZE // BITS
WIDTH = WORDS * BITS
HEIGHT = (SCREEN_HEIGHT - STATUS_HEIGHT) // CELL_SIZE

WHITE = (255, 255, 255)

# Fixed patterns, as x,y pairs.
GUN = (24, 0, 22, 1, 24, 1, 12, 2, 13, 2, 20, 2, 21, 2, 34, 2, 35, 2,
       11, 3, 15, 3, 20, 3, 21, 3, 34, 3, 35, 3, 0, 4, 1, 4, 10, 4, 16, 4,
       20, 4, 21, 4, 0, 5, 1, 5, 10, 5, 14, 5, 16, 5, 17, 5, 22, 5, 24, 5,
       10, 6, 16, 6, 24, 6, 11, 7, 15, 7, 12, 8, 13, 8)
R_PENTOMINO = (1, 0, 2, 0, 0, 1, 1, 1, 1, 2)
GLIDER = (1, 0, 2, 1, 0, 2, 1, 2, 2, 2)

# Name, cells and the board position of the top left corner.
PATTERNS = (
    ("Random", None, 0, 0),
    ("Glider gun", GUN, 4, 4),
    ("R-pentomino", R_PENTOMINO, 46, 20),
    ("Glider", GLIDER, 2, 2),
)


def empty_board():
    return [[0] * WORDS for y in range(HEIGHT)]


def new_board(cells, left, top):
    """Return a board holding a pattern, or random cells if cells is None."""
    board = empty_board()
    if cells is None:
        for row in board:
            for i in range(WORDS):
                for bit in range(BITS):
                    if random.random() < DENSITY:
                        row[i] |= 1 << bit
        return board
    for n in range(0, len(cells), 2):
        x = left + cells[n]
        board[top + cells[n + 1]][x // BITS] |= 1 << (x % BITS)
    return board


def step(board):
    """Return the next generation. The edges of the board wrap round."""
    new = empty_board()
    for y in range(HEIGHT):
        rows = (board[y - 1], board[y], board[(y + 1) % HEIGHT])
        for i in range(WORDS):
            # Add up the eight neighbours of every bit at once. A bit of
            # ones, twos and fours holds part of that cell's total.
            ones = twos = fours = 0
            for r in range(3):
                row = rows[r]
                word = row[i]
                after = row[(i + 1) % WORDS]
                west = ((word << 1) | (row[i - 1] >> (BITS - 1))) & MASK
                east = (word >> 1) | ((after & 1) << (BITS - 1))
                # The middle row does not count the cell itself.
                for n in (west, east, 0 if r == 1 else word):
                    carry = ones & n
                    ones ^= n
                    fours |= twos & carry
                    twos ^= carry
            # Alive with 3 neighbours, or with 2 if it was alive already.
            new[y][i] = twos & ~fours & (ones | rows[1][i])
    return new


def draw_cell(x, y, colour):
    for dx in range(CELL_SIZE - 1):
        for dy in range(CELL_SIZE - 1):
            set_pixel(x * CELL_SIZE + dx, y * CELL_SIZE + dy, colour)


def draw_changes(old, new):
    """Redraw only the cells that differ between two boards."""
    for y in range(HEIGHT):
        for i in range(WORDS):
            changed = old[y][i] ^ new[y][i]
            bit = 0
            while changed:
                if changed & 1:
                    alive = (new[y][i] >> bit) & 1
                    draw_cell(i * BITS + bit, y, ALIVE if alive else WHITE)
                changed >>= 1
                bit += 1


def write(x, width, text):
    """Write text in the status line, clearing what was there."""
    top = SCREEN_HEIGHT - STATUS_HEIGHT
    for px in range(x, x + width):
        for py in range(top, SCREEN_HEIGHT):
            set_pixel(px, py, WHITE)
    draw_string(x, top, text, TEXT, "small")


def show_pattern(number):
    """Clear the screen, draw a new pattern and return its board."""
    name, cells, left, top = PATTERNS[number]
    board = new_board(cells, left, top)
    clear_screen()
    draw_changes(empty_board(), board)
    write(0, 100, name)
    write(184, 200, "EXE pause  Up next  BACK quit")
    write(100, 80, "Gen 0")
    show_screen()
    return board


def main():
    number = START
    board = show_pattern(number)
    generation = 0
    paused = False
    last_key = None
    while True:
        key = getkey()
        # Act once for each press, however long the key is held.
        pressed = None if key == last_key else key
        last_key = key
        if pressed == 22:  # BACK
            break
        if pressed in (95, 24):  # EXE or OK
            paused = not paused
        if pressed == 14:  # Up
            number = (number + 1) % len(PATTERNS)
            board = show_pattern(number)
            generation = 0
            continue
        if paused and pressed != 25:  # Right steps while paused
            continue
        new = step(board)
        draw_changes(board, new)
        board = new
        generation += 1
        write(100, 80, "Gen %d" % generation)
        show_screen()


main()
