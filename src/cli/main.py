import curses
import time  # Import time for FPS control
from core.tiles import Tile
from core.level import import_map_from_index
from core.utils_types import *
from core.splash_text import get_splash_text
from enum import Enum, auto
from cli.cli_logging import *
from core.consts import *
import sys

class GAME_STATES(Enum):
    MENU = auto()
    LEVEL_SELECTION = auto()
    RUNNING = auto()

# Define the target FPS
TARGET_FPS = 30
FRAME_TIME = 1.0 / TARGET_FPS  # Time per frame in seconds

SCREEN_WIDTH = 50
SCREEN_HEIGHT = 20

TITLE_TEXT = "DUUUUDE"
START_GAME_TEXT = "Enter to start the game"


def display_tile(stdscr: curses.window, p: Pos, tile: Tile) -> None:
    """Display tile information on the screen."""
    stdscr.addstr(p.x, p.y, tile.ascii)

def display_grid(grid: list[list[Tile]], stdscr: curses.window, origin: Pos) -> None:
    """Display the entire grid of tiles on the screen."""
    for i, row in enumerate(grid):
        for j, tile in enumerate(row):
            display_tile(stdscr, Pos(i, j)+origin, tile)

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
    selection_index = 0
    game_state = GAME_STATES.MENU
    splash = get_splash_text()
    
    max_y, max_x = stdscr.getmaxyx()

    while not end:
        current_time = time.time()
        elapsed_time = current_time - last_time

        # Handle input (non-blocking)
        key = stdscr.getch()
        if key == ord('q'):
            end = True
        
        # Update and render at fixed FPS
        if elapsed_time >= FRAME_TIME or elapsed_time < 0:
            last_time = current_time

            stdscr.clear()

            if max_y < SCREEN_HEIGHT or max_x < SCREEN_WIDTH:
                stdscr.addstr(0, 0, "Terminal too small")
                continue

            
            match game_state:
                case GAME_STATES.MENU:
                    render_menu(stdscr, splash)
                    if key == ord('\n'): 
                        game_state = GAME_STATES.LEVEL_SELECTION



                case GAME_STATES.LEVEL_SELECTION:
                    if key == curses.KEY_RIGHT:
                        selection_index += 1
                    elif key == curses.KEY_LEFT:
                        selection_index -= 1

                    level = import_map_from_index("../data/maps", selection_index)
                    
                    stdscr.addstr(SCREEN_HEIGHT//2, 1, "<")
                    stdscr.addstr(SCREEN_HEIGHT//2, X_MAX+2, ">")
                    display_grid(level.grid, stdscr, Pos(3, 3))
                    stdscr.addstr(2, 2+(X_MAX-len(level.name))//2, level.name)



                case GAME_STATES.RUNNING:
                    display_grid(map, stdscr, Pos(1, 1))
                    


            
            
            stdscr.refresh()
        else:
            # Sleep for the remaining frame time
            time.sleep(FRAME_TIME - elapsed_time)
    
    terminate_curses(stdscr)
