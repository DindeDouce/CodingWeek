import curses
import time
from enum import Enum, auto

from core.tiles import Tile
from core.level import import_map_from_index, Level_template
from core.game_instance import Game_instance
from core.utils_types import *
from core.splash_text import get_random_splash_text
from core.pathfinding import Astar
from core.consts import *

from cli.cli_logging import *


class GAME_STATES(Enum):
    MENU = auto()
    LEVEL_SELECTION = auto()
    RUNNING = auto()

# Define the target FPS
TARGET_FPS = 30
FRAME_TIME = 1.0 / TARGET_FPS  # Time per frame in seconds

SCREEN_WIDTH = X_MAX + 30 # Overall screen width
SCREEN_HEIGHT = Y_MAX + 10 # Overall screen height

SELECTION_MENU_HEIGHT = 12 # Height of the selection menu

GAME_ORIGIN = Pos(2, 2) # Origin point for the game grid display

# String constants
TITLE_TEXT = "DUUUUDE"
START_GAME_TEXT = "Enter to start the game"
SELECT_TEXT = "Press Enter to select this level"
CLOSE_TEXT = "Press 'c' to close"
TERMINAL_TOO_SMALL_TEXT = "Terminal too small"

def display_char(stdscr: curses.window, p: Pos, char: str, origin: Pos=GAME_ORIGIN) -> None:
    """Display a single character on the screen."""
    stdscr.addstr(p.x + origin.x, p.y + origin.y, char)

def display_tile(stdscr: curses.window, p: Pos, tile: Tile) -> None:
    """Display tile information on the screen."""
    stdscr.addstr(p.x, p.y, tile.ascii)

def display_grid(grid: list[list[Tile]], stdscr: curses.window, origin: Pos=GAME_ORIGIN) -> None:
    """Display the entire grid of tiles on the screen."""
    for i, row in enumerate(grid):
        for j, tile in enumerate(row):
            display_tile(stdscr, Pos(i, j)+origin, tile)

def display_level_select(stdscr: curses.window, level: Level_template) -> None:
    """Display level selection information."""
    stdscr.addstr(SCREEN_HEIGHT//2, 1, "<")
    stdscr.addstr(SCREEN_HEIGHT//2, X_MAX+4, ">")
    display_grid(level.grid, stdscr, Pos(3, 3))

    wave_text = "Number of waves: " + str(len(level.waves))


    stdscr.addstr(Y_MAX+4, 2+(X_MAX-len(wave_text))//2, wave_text)
    stdscr.addstr(Y_MAX+6, 2+(X_MAX-len(SELECT_TEXT))//2, SELECT_TEXT)
    stdscr.addstr(2, 2+(X_MAX-len(level.name))//2, level.name)
    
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

    stdscr.addstr(SCREEN_HEIGHT//3, (SCREEN_WIDTH - len(TITLE_TEXT)) // 2, TITLE_TEXT)
    stdscr.addstr(SCREEN_HEIGHT//2, (SCREEN_WIDTH - len(START_GAME_TEXT)) // 2, START_GAME_TEXT)

def main(stdscr: curses.window) -> None:
    """Main function to run the CLI application."""
    clear_log()

    init_curses(stdscr)
    stdscr.clear()

    
    end = False
    last_time = time.time()
    selection_index = int()
    cursor = Pos(0, 0)
    level = None
    game_instance = None
    game_state = GAME_STATES.MENU
    splash = get_random_splash_text()
    selection = False
    
    max_y, max_x = stdscr.getmaxyx()

    while not end:
        current_time = time.time()
        elapsed_time = current_time - last_time

        key = stdscr.getch()

        # Exit on 'q' key press
        if key == ord('q'):
            end = True
        
        # Update and render at fixed FPS
        if elapsed_time >= FRAME_TIME or elapsed_time < 0:
            last_time = current_time

            stdscr.clear()


            # Check terminal size
            if max_y < SCREEN_HEIGHT or max_x < SCREEN_WIDTH:
                stdscr.addstr(0, 0, TERMINAL_TOO_SMALL_TEXT)
                continue

            
            match game_state:
                case GAME_STATES.MENU:
                   # Input handling
                    
                    if key == ord('\n'): 
                        selection_index = 0
                        level = import_map_from_index(MAPS_PATH, selection_index)
                        game_state = GAME_STATES.LEVEL_SELECTION

                    # Rendering
                    
                    render_menu(stdscr, splash)

                case GAME_STATES.LEVEL_SELECTION:

                    flag = False
                    
                    # Input handling

                    if key == curses.KEY_RIGHT:
                        selection_index += 1
                        flag = True
                    elif key == curses.KEY_LEFT:
                        selection_index -= 1
                        flag = True

                    if flag:
                        level = import_map_from_index("../data/maps", selection_index)

                    if key == ord('\n'):
                        game_instance = Game_instance(level)
                        cursor = Pos(0, 0)
                        game_state = GAME_STATES.RUNNING

                    # Rendering

                    display_level_select(stdscr, level)



                case GAME_STATES.RUNNING:
                    display_grid(game_instance.grid, stdscr)
                    
                    if not selection:
                        if key == curses.KEY_UP and cursor.x > 0:
                            cursor = cursor + Pos(-1, 0)
                        elif key == curses.KEY_DOWN and cursor.x < X_MAX-1:
                            cursor = cursor + Pos(1, 0)
                        elif key == curses.KEY_LEFT and cursor.y > 0:
                            cursor = cursor + Pos(0, -1)
                        elif key == curses.KEY_RIGHT and cursor.y < Y_MAX-1:  
                            cursor = cursor + Pos(0, 1)

                        if key == ord('\n'):
                            selection = True

                    else:
                        display_selection_menu(stdscr, cursor, game_instance)

                        if key == ord('c'):
                            selection = False
                    display_char(stdscr, cursor, "X")
                    display_money(stdscr, game_instance.gold)
                    

                    
                    # path = Astar(game_instance.grid, Pos(1, 1), Pos(X_MAX-2, Y_MAX-2))
                    # for p in path:
                    #         display_char(stdscr, p, "*")
                    
            
            stdscr.refresh()
        else:
            # Sleep for the remaining frame time
            time.sleep(FRAME_TIME - elapsed_time)
    
    terminate_curses(stdscr)
