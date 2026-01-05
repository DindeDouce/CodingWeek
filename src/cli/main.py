import curses
import time  # Import time for FPS control
from core.tiles import Tile
from core.level import import_map_from_index, Level_template
from core.game_instance import Game_instance
from core.utils_types import *
from core.splash_text import get_splash_text
from enum import Enum, auto
from cli.cli_logging import *
from core.pathfinding import Astar
from core.consts import *
import sys

class GAME_STATES(Enum):
    MENU = auto()
    LEVEL_SELECTION = auto()
    RUNNING = auto()

# Define the target FPS
TARGET_FPS = 30
FRAME_TIME = 1.0 / TARGET_FPS  # Time per frame in seconds

SCREEN_WIDTH = X_MAX + 30
SCREEN_HEIGHT = Y_MAX + 10

GAME_ORIGIN = Pos(2, 2)

TITLE_TEXT = "DUUUUDE"
START_GAME_TEXT = "Enter to start the game"
SELECT_TEXT = "Press Enter to select this level"

def display_char(stdscr: curses.window, p: Pos, char: str, origin: Pos) -> None:
    """Display a single character on the screen."""
    stdscr.addstr(p.x + origin.x, p.y + origin.y, char)

def display_tile(stdscr: curses.window, p: Pos, tile: Tile) -> None:
    """Display tile information on the screen."""
    stdscr.addstr(p.x, p.y, tile.ascii)

def display_grid(grid: list[list[Tile]], stdscr: curses.window, origin: Pos) -> None:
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
    selection_index = -1
    cursor = Pos(0, 0)
    selected_level = None
    game_instance = None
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
                        selection_index = 0
                        level = import_map_from_index("../data/maps", selection_index)
                        game_state = GAME_STATES.LEVEL_SELECTION


                case GAME_STATES.LEVEL_SELECTION:
                    flag = False
                    if key == curses.KEY_RIGHT:
                        selection_index += 1
                        flag = True
                    elif key == curses.KEY_LEFT:
                        selection_index -= 1
                        flag = True

                    if flag:
                        level = import_map_from_index("../data/maps", selection_index)
                        selected_level = level

                    display_level_select(stdscr, level)

                    if key == ord('\n'):
                        game_instance = Game_instance(selected_level)
                        game_state = GAME_STATES.RUNNING



                case GAME_STATES.RUNNING:
                    display_grid(game_instance.grid, stdscr, GAME_ORIGIN)
                    
                    path = Astar(game_instance.grid, Pos(1, 1), Pos(X_MAX-2, Y_MAX-2))

                    for p in path:
                        display_char(stdscr, p, "*", GAME_ORIGIN)
                
            
            stdscr.refresh()
        else:
            # Sleep for the remaining frame time
            time.sleep(FRAME_TIME - elapsed_time)
    
    terminate_curses(stdscr)
