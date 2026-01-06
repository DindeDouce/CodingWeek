
class Pos():
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __add__(self, p):
        return Pos(self.x + p.x, self.y + p.y)

    def __eq__(self, value):
        return self.x == value.x and self.y == value.y

    def __ne__(self, value):
        return not self.__eq__(value)

    def __hash__(self):
        return (str(self.x)+","+str(self.y)).__hash__()
    def __lt__(self, other):
        if self.x == other.x:
            return self.y < other.y
        return self.x < other.x
    def __gt__(self, other):
        if self.x == other.x:
            return self.y > other.y
        return self.x > other.x