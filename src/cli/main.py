import curses
import time  # Import time for FPS control
from core.tiles import Tile
from core.level import import_map
from core.utils_types import *

# Define the target FPS
TARGET_FPS = 30
FRAME_TIME = 1.0 / TARGET_FPS  # Time per frame in seconds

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

def main(stdscr: curses.window) -> None:
    """Main function to run the CLI application."""
    init_curses(stdscr)

    map = import_map("../assets/map1.map")
    stdscr.clear()
    
    end = False
    last_time = time.time()
    frame_count = 0
    sec = 0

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

            frame_count += 1
            if frame_count % TARGET_FPS == 0:
                frame_count = 0

            stdscr.clear()
            
            display_grid(map, stdscr, Pos(1, 1))
            
            stdscr.refresh()
        else:
            # Sleep for the remaining frame time
            time.sleep(FRAME_TIME - elapsed_time)
    
    terminate_curses(stdscr)
