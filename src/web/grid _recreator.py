from ..core.buildings.tiles import *
from ..core.utils_types import Pos

def num_to_tile(num):
    lookup = {
        0: 0, # VOID
        1: 3, # WALL
        2: 2, # FLOOR
        3: 1, # BUILDING
        4: 1, # BUILDING
        5: 4, # TREASURE
        6: 5  # ENTRANCE
    }
    tile_index = lookup.get(num, 0)
    return ALL_TILES[tile_index]
def index_to_grid(ind):
    return [[num_to_tile(i) for i in j]for j in ind]