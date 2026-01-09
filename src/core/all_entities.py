from .entity import Entity, STRATS
from .utils_types import Pos


#Classes utilisées pour les tests

class Paladin(Entity):
    ascii = "P"
    name = "Paladin"
    def __init__(self):
        super().__init__(Pos(0, 0), False, 50, 30, self.name, 2)

class Rat(Entity):
    ascii = "r"
    name = "Rat"
    def __init__(self):
        super().__init__(Pos(0, 0), False, 1, 1, self.name, 2)


#Classes réelles

class Eel(Entity):
    ascii = "e"

    def __init__(self):
        p = Pos(0,0)
        ally = False
        maxhp = 700
        strength = 100
        name = "Eel"
        speed = 1
        super().__init__(p, ally, maxhp, strength, name, speed)

    def get_ai(self):
        return STRATS.ATTACK
        #l'anguille veut djoufara les tours
    


class Clod(Entity):
    ascii = "c"

    def __init__(self):
        p = Pos(0,0)
        ally = False
        maxhp = 3000
        strength = 30
        name = "Clod"
        speed = 5
        super().__init__(p, ally, maxhp, strength, name, speed)

class Seal(Entity):
    ascii = "s"

    def __init__(self):
        p = Pos(0,0)
        ally = False
        maxhp = 1500
        strength = 30
        name = "Seal"
        speed = 3
        super().__init__(p, ally, maxhp, strength, name, speed)

class Fih(Entity):
    ascii = "f"

    def __init__(self):
        p = Pos(0,0)
        ally = False
        maxhp = 2500
        strength = 20
        name = "Fih"
        speed = 4
        super().__init__(p, ally, maxhp, strength, name, speed)

    def get_ai(self):
        return STRATS.SMARTER
        

class Turtle(Entity):
    ascii = "t"

    def __init__(self):
        p = Pos(0,0)
        ally = False
        maxhp = 5000
        strength = 25
        name = "Turtle"
        speed = 6
        super().__init__(p, ally, maxhp, strength, name, speed)


ALL_ENTITIES: list[Entity] = [Paladin,
                             Rat, 
                             Eel, 
                             Clod, 
                             Seal, 
                             Fih,
                             Turtle]
