from .entity import Entity
from .utils_types import Pos


#Classes utilisées pour les tests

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


#Classes réelles

class Eel(Entity):
    ascii = "e"

    def __init__(self):
        p = Pos(0,0)
        ally = False
        maxhp = 80
        strength = 50
        name = "Eel"
        speed = 1
        super().__init__(p, ally, maxhp, strength, name, speed)

class Clod(Entity):
    ascii = "c"

    def __init__(self):
        p = Pos(0,0)
        ally = False
        maxhp = 300
        strength = 5
        name = "Clod"
        speed = 5
        super().__init__(p, ally, maxhp, strength, name, speed)

class Seal(Entity):
    ascii = "s"

    def __init__(self):
        p = Pos(0,0)
        ally = False
        maxhp = 150
        strength = 30
        name = "Seal"
        speed = 3
        super().__init__(p, ally, maxhp, strength, name, speed)

class Fish(Entity):
    ascii = "f"

    def __init__(self):
        p = Pos(0,0)
        ally = False
        maxhp = 250
        strength = 15
        name = "Fish"
        speed = 4
        super().__init__(p, ally, maxhp, strength, name, speed)

class Turtle(Entity):
    ascii = "t"

    def __init__(self):
        p = Pos(0,0)
        ally = False
        maxhp = 500
        strength = 1
        name = "Turtle"
        speed = 6
        super().__init__(p, ally, maxhp, strength, name, speed)


ALL_ENTITIES: list[Entity] = [Paladin,
                             Rat, 
                             Eel, 
                             Clod, 
                             Seal, 
                             Fish,
                             Turtle]
