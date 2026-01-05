import curses
import time
from enum import Enum, auto

from core.level import import_map_from_index
from core.utils_types import Pos
from core.splash_text import get_random_splash_text
from core.consts import MAPS_PATH, X_MAX, Y_MAX

from cli.cli_logging import clear_log
from cli.cli_display import (
    display_char, display_grid, display_level_select,
    display_selection_menu, display_money, render_menu,
    init_curses, terminate_curses,
    SCREEN_WIDTH, SCREEN_HEIGHT, TERMINAL_TOO_SMALL_TEXT
)
from core.game_instance import Game_instance


class GAME_STATES(Enum):
    MENU = auto()
    LEVEL_SELECTION = auto()
    RUNNING = auto()

# Define the target FPS
TARGET_FPS = 30
FRAME_TIME = 1.0 / TARGET_FPS  # Time per frame in seconds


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

            stdscr.erase()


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
