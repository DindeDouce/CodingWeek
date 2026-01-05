from entity import Entity
from utils_types import Pos


class Paladin(Entity):
    def __init__(self):
        super.__init__(Pos(0, 0), False, 50, 30, 20, 5)
