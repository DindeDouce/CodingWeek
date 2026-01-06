import curses
from typing import Tuple
from core.tiles import Tile
from core.buildings.building import Building
from core.level import Level_template
from core.game_instance import Game_instance
from core.utils_types import Pos
from core.consts import *
from cli.cli_colors import *

# Define constants for display
SCREEN_WIDTH = X_MAX + 100  # Overall screen width
SCREEN_HEIGHT = Y_MAX + 10  # Overall screen height

GAME_ORIGIN = Pos(2, 2)  # Origin point for the game grid display

SELECTION_MENU_HEIGHT = 12  # Height of the selection menu
SELECTION_MENU_ORIGIN = Pos(2, X_MAX + 5) # Origin point for the selection menu


# String constants
TITLE_TEXT = "DUUUUDE"
START_GAME_TEXT = "Enter to start the game"
SELECT_TEXT = "Press Enter to select this level"
CLOSE_TEXT = "Press 'c' to close"
TERMINAL_TOO_SMALL_TEXT = "Terminal too small"
DELETE_TEXT = "Press 'd' to delete this building"
BUILD_TITLE_TEXT = "* Build *"

def display_char(stdscr: curses.window, p: Pos, char: str, color: int = DEFAULT_COLOR, origin: Pos = GAME_ORIGIN) -> None:
    """Display a single character on the screen."""
    stdscr.addstr(p.x + origin.x, p.y + origin.y, char, curses.color_pair(color))


def display_tile(stdscr: curses.window, p: Pos, tile: Tile, color: int = DEFAULT_COLOR, origin: Pos = GAME_ORIGIN) -> None:
    """Display tile information on the screen."""
    np = p + origin
    stdscr.addstr(np.x, np.y, tile.ascii, curses.color_pair(color))

def display_tower(stdscr: curses.window, p: Pos, building: Building, color: int = DEFAULT_COLOR, origin: Pos = GAME_ORIGIN) -> None:
    """Display building information on the screen."""
    np = p + origin
    stdscr.addstr(np.x, np.y, 'T', curses.color_pair(color))

def display_game_instance(game_instance: Game_instance, stdscr: curses.window) -> None:
    """Display the entire game instance on the screen."""
    display_grid(game_instance.grid, stdscr, origin=GAME_ORIGIN)
    for building in game_instance.buildings:
        display_tower(stdscr, building.pos, building, origin=GAME_ORIGIN)
    display_money(stdscr, game_instance.gold)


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

def display_selection_info(stdscr: curses.window, cursor: Pos, game_instance: Game_instance) -> Tuple[Building | None, bool]:
    """Display information about the current selection."""
    info_origin = SELECTION_MENU_ORIGIN

    tile_info = game_instance.get_tile_info(cursor)

    info_text = str()
    cursor_color = int()
    open_menu = False
    selected = None
    placeable_buildings = game_instance.get_placeable_buildings(cursor)


    if "monsters" in tile_info or "hero" in tile_info:
        info_text = "Cannot build here!"
        cursor_color = CURSOR_INVALID_COLOR

    elif not placeable_buildings:
        info_text = "No buildings available to build here!"
        cursor_color = CURSOR_INVALID_COLOR

    elif "building" in tile_info:
        building = tile_info["building"]
        name_text = f"{building.name} level {building.level}"
        stdscr.addstr(info_origin.x + 2, info_origin.y, name_text)
    
        open_menu = True
        if building.is_upgradable():
            info_text = f"Upgrade cost: {building.get_upgrade_cost()}$"
            
        else:
            info_text = "Max level reached!"

        stdscr.addstr(info_origin.x + 4, info_origin.y, info_text)

        action = "Press enter to modify!"
        stdscr.addstr(info_origin.x + 6, info_origin.y, action)
        selected = building
        cursor_color = CURSOR_UPGRADE_COLOR

        return selected, open_menu

    else:
        info_text = "Press enter to build here!"
        open_menu = True
        # TODO: add info on what can be built here
        cursor_color = CURSOR_VALID_COLOR

    display_tile(stdscr, cursor, game_instance.grid[cursor.x][cursor.y], cursor_color, GAME_ORIGIN)
    stdscr.addstr(info_origin.x, info_origin.y, info_text)
    return selected, open_menu


def display_upgrade_menu(stdscr: curses.window, cursor: Pos, game_instance: Game_instance, tower: Building) -> None:
    """Display the selection menu for upgrading entities."""

    # Upgrade menu content
    if tower.is_upgradable():
        stdscr.addstr(SELECTION_MENU_ORIGIN.x + 2, SELECTION_MENU_ORIGIN.y + 2, f"Upgrade {tower.name} to level {tower.level + 1}")
        stdscr.addstr(SELECTION_MENU_ORIGIN.x + 4, SELECTION_MENU_ORIGIN.y + 2, f"Cost: {tower.get_upgrade_cost()}$")
    else:
        stdscr.addstr(SELECTION_MENU_ORIGIN.x + 4, SELECTION_MENU_ORIGIN.y + 2, "Max level reached!")
    
    stdscr.addstr(SELECTION_MENU_ORIGIN.x + 6, SELECTION_MENU_ORIGIN.y + 2, DELETE_TEXT)
    

    stdscr.addstr(SELECTION_MENU_ORIGIN.x + 1, SELECTION_MENU_ORIGIN.y + (SCREEN_WIDTH - SELECTION_MENU_ORIGIN.y - 2 - len(BUILD_TITLE_TEXT)) // 2, BUILD_TITLE_TEXT)

    display_tile(stdscr, cursor, game_instance.grid[cursor.x][cursor.y], CURSOR_VALID_COLOR, GAME_ORIGIN)
    stdscr.addstr(SELECTION_MENU_ORIGIN.x + SELECTION_MENU_HEIGHT - 2, SCREEN_WIDTH - 2 - len(CLOSE_TEXT) - 1, CLOSE_TEXT)

    
    # Selection menu border
    for x in range(SELECTION_MENU_ORIGIN.y, SCREEN_WIDTH - 2):
        stdscr.addstr(SELECTION_MENU_ORIGIN.x, x, "-")
        stdscr.addstr(SELECTION_MENU_ORIGIN.x + SELECTION_MENU_HEIGHT - 1, x, "-")

    for y in range(SELECTION_MENU_ORIGIN.x, SELECTION_MENU_ORIGIN.x + SELECTION_MENU_HEIGHT):
        stdscr.addstr(y, SELECTION_MENU_ORIGIN.y, "|")
        stdscr.addstr(y, SCREEN_WIDTH - 2, "|")

def display_building_menu(stdscr: curses.window, cursor: Pos, game_instance: Game_instance, placeable_buildings: list[str], index: int) -> None:
    """Display the selection menu for building entities."""

    building = placeable_buildings[index%len(placeable_buildings)]

    # Building menu content
    name = building.name
    desc = building.get_short_desc()
    cost = f"{building.get_construction_cost()}$"

    stdscr.addstr(SELECTION_MENU_ORIGIN.x + 1, SELECTION_MENU_ORIGIN.y + (SCREEN_WIDTH - SELECTION_MENU_ORIGIN.y - 2 - len(BUILD_TITLE_TEXT)) // 2, BUILD_TITLE_TEXT)

    stdscr.addstr(SELECTION_MENU_ORIGIN.x + 2, SELECTION_MENU_ORIGIN.y + (SCREEN_WIDTH - SELECTION_MENU_ORIGIN.y - 2 - len(name)) // 2, name)
    stdscr.addstr(SELECTION_MENU_ORIGIN.x + 3, SELECTION_MENU_ORIGIN.y + (SCREEN_WIDTH - SELECTION_MENU_ORIGIN.y - 2 - len(desc)) // 2, desc)
    
    color = DEFAULT_COLOR
    if game_instance.gold < building.get_construction_cost():
        color = RED_TEXT_COLOR

    stdscr.addstr(SELECTION_MENU_ORIGIN.x + 4, SELECTION_MENU_ORIGIN.y + (SCREEN_WIDTH - SELECTION_MENU_ORIGIN.y - 2 - len(cost)) // 2, cost, curses.color_pair(color))

    arrows = "< >"
    stdscr.addstr(SELECTION_MENU_ORIGIN.x + SELECTION_MENU_HEIGHT - 4, SELECTION_MENU_ORIGIN.y + (SCREEN_WIDTH - SELECTION_MENU_ORIGIN.y - 2 - len(arrows)) // 2, arrows)

    display_tile(stdscr, cursor, game_instance.grid[cursor.x][cursor.y], CURSOR_VALID_COLOR, GAME_ORIGIN)
    stdscr.addstr(SELECTION_MENU_ORIGIN.x + SELECTION_MENU_HEIGHT - 2, SCREEN_WIDTH - 2 - len(CLOSE_TEXT) - 1, CLOSE_TEXT)

    # Selection menu border
    for x in range(SELECTION_MENU_ORIGIN.y, SCREEN_WIDTH - 2):
        stdscr.addstr(SELECTION_MENU_ORIGIN.x, x, "-")
        stdscr.addstr(SELECTION_MENU_ORIGIN.x + SELECTION_MENU_HEIGHT - 1, x, "-")

    for y in range(SELECTION_MENU_ORIGIN.x, SELECTION_MENU_ORIGIN.x + SELECTION_MENU_HEIGHT):
        stdscr.addstr(y, SELECTION_MENU_ORIGIN.y, "|")
        stdscr.addstr(y, SCREEN_WIDTH - 2, "|")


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
