from core.entity import Entity
from core.utils_types import Pos


class Paladin(Entity):
    ascii = "P"

    def __init__(self):
        super().__init__(Pos(0, 0), False, 50, 30, 20)

class Rat(Entity):
    ascii = "r"

    def __init__(self):
        super().__init__(Pos(0, 0), False, 1, 1, 1)


ALL_ENTITYS: list[Entity] = [Paladin,
                             Rat]
