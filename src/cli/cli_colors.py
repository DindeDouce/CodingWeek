import curses

# Define color pairs
DEFAULT_COLOR = 0
CURSOR_INVALID_COLOR = 1
CURSOR_UPGRADE_COLOR = 3
CURSOR_VALID_COLOR = 2
RED_TEXT_COLOR = 4

def init_colors() -> None:
    """Initialize color pairs for curses."""

    if not curses.has_colors():
        raise Exception("Terminal does not support colors.")

    curses.start_color()
    
    curses.init_pair(CURSOR_VALID_COLOR, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(CURSOR_UPGRADE_COLOR, curses.COLOR_CYAN, curses.COLOR_BLACK)
    curses.init_pair(CURSOR_INVALID_COLOR, curses.COLOR_RED, curses.COLOR_BLACK)
    curses.init_pair(RED_TEXT_COLOR, curses.COLOR_RED, curses.COLOR_BLACK)