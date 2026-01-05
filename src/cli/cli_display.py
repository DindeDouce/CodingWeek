import curses
from core.tiles import Tile
from core.level import Level_template
from core.game_instance import Game_instance
from core.utils_types import Pos
from core.consts import *


# Define constants for display
SCREEN_WIDTH = X_MAX + 30  # Overall screen width
SCREEN_HEIGHT = Y_MAX + 10  # Overall screen height
SELECTION_MENU_HEIGHT = 12  # Height of the selection menu
GAME_ORIGIN = Pos(2, 2)  # Origin point for the game grid display

# Define color pairs
DEFAULT_COLOR = 0
CURSOR_COLOR = 1

# String constants
TITLE_TEXT = "DUUUUDE"
START_GAME_TEXT = "Enter to start the game"
SELECT_TEXT = "Press Enter to select this level"
CLOSE_TEXT = "Press 'c' to close"
TERMINAL_TOO_SMALL_TEXT = "Terminal too small"

def init_colors() -> None:
    """Initialize color pairs for curses."""

    if not curses.has_colors():
        raise Exception("Terminal does not support colors.")

    curses.start_color()
    curses.init_pair(CURSOR_COLOR, curses.COLOR_RED, curses.COLOR_BLACK)

def display_char(stdscr: curses.window, p: Pos, char: str, color: int = DEFAULT_COLOR, origin: Pos = GAME_ORIGIN) -> None:
    """Display a single character on the screen."""
    stdscr.addstr(p.x + origin.x, p.y + origin.y, char, curses.color_pair(color))


def display_tile(stdscr: curses.window, p: Pos, tile: Tile, color: int = DEFAULT_COLOR, origin: Pos = GAME_ORIGIN) -> None:
    """Display tile information on the screen."""
    np = p + origin
    stdscr.addstr(np.x, np.y, tile.ascii, curses.color_pair(color))


def display_grid(grid: list[list[Tile]], stdscr: curses.window, origin: Pos = GAME_ORIGIN) -> None:
    """Display the entire grid of tiles on the screen."""
    for i, row in enumerate(grid):
        for j, tile in enumerate(row):
            display_tile(stdscr, Pos(i, j), tile, origin=origin)


def display_level_select(stdscr: curses.window, level: Level_template) -> None:
    """Display level selection information."""
    stdscr.addstr(SCREEN_HEIGHT // 2, 1, "<")
    stdscr.addstr(SCREEN_HEIGHT // 2, X_MAX + 4, ">")
    display_grid(level.grid, stdscr, Pos(3, 3))

    wave_text = "Number of waves: " + str(len(level.waves))

    stdscr.addstr(Y_MAX + 4, 2 + (X_MAX - len(wave_text)) // 2, wave_text)
    stdscr.addstr(Y_MAX + 6, 2 + (X_MAX - len(SELECT_TEXT)) // 2, SELECT_TEXT)
    stdscr.addstr(2, 2 + (X_MAX - len(level.name)) // 2, level.name)


def display_selection_menu(stdscr: curses.window, cursor: Pos, game_instance: Game_instance) -> None:
    """Display the selection menu for placing entities."""
    menu_origin = Pos(2, X_MAX + 5)

    # Selection menu border
    for x in range(menu_origin.y, SCREEN_WIDTH - 2):
        stdscr.addstr(menu_origin.x, x, "-")
        stdscr.addstr(menu_origin.x + SELECTION_MENU_HEIGHT - 1, x, "-")

    for y in range(menu_origin.x, menu_origin.x + SELECTION_MENU_HEIGHT):
        stdscr.addstr(y, menu_origin.y, "|")
        stdscr.addstr(y, SCREEN_WIDTH - 2, "|")

    # Close button
    stdscr.addstr(menu_origin.x + SELECTION_MENU_HEIGHT - 2, SCREEN_WIDTH - 2 - len(CLOSE_TEXT) - 1, CLOSE_TEXT)


def display_money(stdscr: curses.window, gold: int) -> None:
    """Display the player's current gold."""
    money_text = f"{gold}$"
    stdscr.addstr(1, SCREEN_WIDTH - len(money_text) - 2, money_text)


def render_menu(stdscr: curses.window, splash: str) -> None:
    """Render the main menu."""
    # Screen borders
    for x in range(SCREEN_WIDTH):
        stdscr.addstr(0, x, "-")
        stdscr.addstr(SCREEN_HEIGHT - 1, x, "-")

    for y in range(SCREEN_HEIGHT):
        stdscr.addstr(y, 0, "|")
        stdscr.addstr(y, SCREEN_WIDTH - 1, "|")

    stdscr.addstr(1, 1, splash)

    stdscr.addstr(SCREEN_HEIGHT // 3, (SCREEN_WIDTH - len(TITLE_TEXT)) // 2, TITLE_TEXT)
    stdscr.addstr(SCREEN_HEIGHT // 2, (SCREEN_WIDTH - len(START_GAME_TEXT)) // 2, START_GAME_TEXT)


def init_curses(stdscr) -> curses.window:
    """Initialize the curses application and return the main window."""
    curses.curs_set(0)  # Hide the cursor
    curses.noecho()
    curses.cbreak()
    stdscr.keypad(True)
    stdscr.nodelay(True)  # Make getch non-blocking
    return stdscr


def terminate_curses(stdscr: curses.window) -> None:
    """Terminate the curses application and restore terminal settings."""
    stdscr.keypad(False)
    curses.echo()
    curses.nocbreak()
    curses.curs_set(1)  # Show the cursor
    curses.endwin()
