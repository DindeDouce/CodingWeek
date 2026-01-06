import curses

# Define color pairs
DEFAULT_COLOR = 0
CURSOR_COLOR = 1

def init_colors() -> None:
    """Initialize color pairs for curses."""

    if not curses.has_colors():
        raise Exception("Terminal does not support colors.")

    curses.start_color()
    curses.init_pair(CURSOR_COLOR, curses.COLOR_RED, curses.COLOR_BLACK)
