from core.building import Building

class Trap(Building):
    def __init__(p, self, c, b, n, noa: int):
        super().__init__(self, c, b, n)
        self.number_of_activation = noa