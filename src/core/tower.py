from core.building import Building

class Tower(Building):
    def __init__(p, self, c, b, n, speed: int, clock: int):
        super().__init__(self, c, b, n)
        self.speed = speed #attack speed
        self.clock = clock