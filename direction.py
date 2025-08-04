class Direction():
    def __init__(self, direction: int):
        if type(direction) == Direction:
            self.direction = direction.direction
        elif type(direction) == int:
            self.direction = direction

    def turn_right(self, times: int = 1):
        for time in range(times):
            self.direction += 1
            self.direction = 0 if self.direction >= 4 else self.direction

    def turn_left(self, times: int = 1):
        for time in range(times):
            self.direction -= 1
            self.direction = 3 if self.direction <= -1 else self.direction

    def move(self, position):
        new_y = position[0]
        new_x = position[1]
        if self.direction % 2 == 0:
            new_y -= self.sign()
        else:
            new_x += self.sign()

        return (new_y, new_x)

    def sign(self):
        return (self.direction < 2) * 2 - 1

    def __eq__(self, other):
        if type(other) == Direction:
            return self.direction == other.direction
        elif type(other) == int:
            return self.direction == other

    def __ne__(self, other):
        return not self == other

    def __gt__(self, other):
        if type(other) == Direction:
            return self.direction > other.direction
        elif type(other) == int:
            return self.direction > other

    def __ge__(self, other):
        return self > other or self == other    

    def __lt__(self, other):
        return not self >= other

    def __le__(self, other):
        return not self > other

    def __add__(self, other):
        if type(other) == Direction:
            return Direction(self.direction + other.direction)
        elif type(other) == int:
            return Direction(self.direction + other)

    def __mod__(self, other):
        if type(other) == Direction:
            return Direction(self.direction % other.direction)
        elif type(other) == int:
            return Direction(self.direction % other)

    def __repr__(self):
        return str(self.direction)