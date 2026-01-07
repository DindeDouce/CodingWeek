from core.buildings.building import Building


class Tower(Building):
    def __init__(self, p, c, b, n, speed: int, clock: int, r: int, hp: int):
        super().__init__(self, c, b, n)
        self.speed = speed  # attack speed
        self.clock = clock
        self.base_range = r
        self.maxhp = hp
        self.hp = hp

    def get_range(self) -> int:
        """
        returns the range of attack of the tower

        :param self: Description
        :return: Description
        :rtype: int
        """
        pass

    def get_speed(self) -> int:
        return self.speed

    def get_hp(self) -> int:
        return self.hp

    def __lt__(self, other):
        return self.clock < other.clock

    def __gt__(self, other):
        return self.clock > other.clock