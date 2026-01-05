import curses
import cli.main
from core.level import import_map
if __name__ == "__main__":

    print(import_map("assets/map1.map").waves)
