from enum import Enum, auto
from core.level import Level_template
from core.utils_types import TasMin
from core.tresor import Tresor


class GAME_PHASE(Enum):
    BUILDING_PHASE = auto()
    FIGHT_PHASE = auto()


class Game_instance():
    def __init__(self, template: Level_template):
        self.template = template
        self.gold = 0
        self.grid = [[x for x in y] for y in template.grid]
        self.monsters = []
        self.heros = []
        self.towers = []
        self.state = GAME_PHASE.BUILDING_PHASE
        self.score = 0
        self.Fileaton = TasMin()
        self.tresor = Tresor(template.tresor)

    def
