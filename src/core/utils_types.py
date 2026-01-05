
class Pos():
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

        def __add__(self, p: Pos) -> Pos:
            return Pos(self.x + p.x, self.y + p.y)
