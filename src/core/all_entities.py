from core.entity import Entity
from core.utils_types import Pos


class Paladin(Entity):
    ascii = "P"

    def __init__(self):
        name = "Paladin"
        super().__init__(Pos(0, 0), False, 50, 30, 20, name)

class Rat(Entity):
    ascii = "r"

    def __init__(self):
        name = "Rat"
        super().__init__(Pos(0, 0), False, 1, 1, 1, name)


ALL_ENTITYS: list[Entity] = [Paladin,
                             Rat]
