from enum import Enum, auto


class TILES_TYPES(Enum):
    VOID = auto()
    BASIC_WALL = auto()
    BASIC_FLOOR = auto()
    BASIC_BUILDING = auto()
    TREASURE = auto()
    ENTRANCE = auto()


class Tile():
    def __init__(self, type: TILES_TYPES, walkable: bool, build: bool, ascii: str):
        self.type = type
        self.walkable = walkable
        self.buildable = build
        self.ascii = ascii

    def __repr__(self):
        return str(self.type)


ALL_TILES = [
    Tile(TILES_TYPES.VOID, False, False, " "),
    Tile(TILES_TYPES.BASIC_BUILDING, True, True, "O"),
    Tile(TILES_TYPES.BASIC_FLOOR, True, False, "."),
    Tile(TILES_TYPES.BASIC_WALL, False, False, "#"),
    Tile(TILES_TYPES.TREASURE, True, False,"T"),
    Tile(TILES_TYPES.ENTRANCE, True, False,"E")
]
