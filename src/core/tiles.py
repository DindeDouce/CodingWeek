from enum import Enum, auto


class TILES_TYPES(Enum):
    VOID = auto()
    BASIC_WALL = auto()
    BASIC_FLOOR = auto()
    BASIC_BUILDING = auto()


class Tile():
    def __init__(self, type: TILES_TYPES, walkable: bool, build: bool):
        self.type = type
        self.walkable = walkable
        self.buildable = build
