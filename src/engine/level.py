from tiles import Tile

class Wave():
    def __init__(self):
        self.a = 1

class Level():
    def __init__(self, grid: list[list[Tile]], waves:list[Wave]):
        self.grid = grid
        self.waves = waves
        self.wave_count = len(waves)

