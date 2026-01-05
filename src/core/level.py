from core.tiles import Tile, ALL_TILES
from core.entity import Entity
from core.all_entities import ALL_ENTITYS


class Level_template():
    def __init__(self, name: str, grid: list[list[Tile]], waves: list[dict[Entity, int]]):
        self.name = name
        self.grid = grid
        self.waves = waves


def import_map(filename):
    f = open(filename, "r").read().split("\n\n")
    grid = f[1]
    x = [list(lis) for lis in grid.split("\n")]
    res = []
    for li in x:
        res_tmp = []
        for c in li:
            for t in ALL_TILES:
                if c == t.ascii:
                    res_tmp.append(t)
                    break
        res.append(res_tmp)

    waves = f[2].split("\n")[:-1]
    print(waves)
    res_wave = []
    for w in waves:
        res_wave_tmp = {}
        monsts = w.split(",")
        for m in monsts:
            tmp = m.split("-")
            monst_ascii = tmp[0]
            num_monst = tmp[1]
            for M in ALL_ENTITYS:
                if M.ascii == monst_ascii:
                    res_wave_tmp[M] = int(num_monst)
                    break
        res_wave.append(res_wave_tmp)
    return Level_template(f[0], res, res_wave)
