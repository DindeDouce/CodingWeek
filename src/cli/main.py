import curses
from core.tiles import Tile
from core.level import import_map
from core.utils_types import *

def display_tile(stdscr: curses.window, p: Pos, tile: Tile) -> None:
    """Display tile information on the screen."""
    stdscr.addstr(p.x, p.y, tile.ascii)

def display_grid(grid: list[list[Tile]], stdscr: curses.window) -> None:
    """Display the entire grid of tiles on the screen."""
    for i, row in enumerate(grid):
        for j, tile in enumerate(row):
            display_tile(stdscr, Pos(i, j), tile)


def main(stdscr: curses.window) -> None:
    """Main function to run the CLI application."""
    stdscr.refresh()
    
    map = import_map("assets/map1.map")
    display_grid(map, stdscr)

    stdscr.getch()