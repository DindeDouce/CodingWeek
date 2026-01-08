from .entity import Entity
from .utils_types import Pos


class Paladin(Entity):
    ascii = "P"
    name = "Paladin"
    def __init__(self):
        super().__init__(Pos(0, 0), False, 50, 30, 20, self.name)

class Rat(Entity):
    ascii = "r"
    name = "Rat"
    def __init__(self):
        super().__init__(Pos(0, 0), False, 1, 1, 1, self.name)


ALL_ENTITIES: list[Entity] = [Paladin,
                             Rat]
