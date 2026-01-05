from core.entity import Entity
from core.utils_types import Pos


class Paladin(Entity):
    ascii = "P"

    def __init__(self):
        super.__init__(super, Pos(0, 0), False, 50, 30, 20, 5, self.ascii)


class Rat(Entity):
    ascii = "r"

    def __init__(self):
        super.__init__(super, Pos(0, 0), False, 1, 1, 1, 1, self.ascii)


ALL_ENTITYS: list[Entity] = [Paladin,
                             Rat]
