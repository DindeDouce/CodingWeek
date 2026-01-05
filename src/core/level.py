from core.tiles import Tile, TILES_TYPES, ALL_TILES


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
    x = [list(lis) for lis in f.split("\n")[:-1]]
    res = []
    for li in x:
        res_tmp = []
        for c in li:
            for t in ALL_TILES:
                if c == t.ascii:
                    res_tmp.append(t)
                    break
        res.append(res_tmp)
    return res


import_map("assets/map1.map")
