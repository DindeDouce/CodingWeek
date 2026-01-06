import curses
import cli.main

if __name__ == "__main__":
    curses.wrapper(cli.main.main)