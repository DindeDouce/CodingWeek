from tiles import Tile, TILES_TYPES


class Wave():
    def __init__(self):
        self.a = 1


class Level_template():
    def __init__(self, grid: list[list[Tile]], waves: list[Wave]):
        self.grid = grid
        self.waves = waves
        self.wave_count = len(waves)


def import_map(filename):
    f = open(filename, "r").read()
    x = [lis for lis in f.split("\n")]
    print(x)


import_map("assets/map1.map")
