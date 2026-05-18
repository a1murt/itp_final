"""ship.py — ship classes (Member 1)"""


class Ship:
    """Base class for a ship."""

    def __init__(self, size, coords):
        self.size = size
        self.coords = coords   # list of [(row, col), ...]
        self.hits = []

    def receive_hit(self, row, col):
        self.hits.append((row, col))

    def is_sunk(self):
        return len(self.hits) == self.size

    def get_type(self):
        return "Ship"

    def __repr__(self):
        return f"{self.get_type()}(size={self.size})"


class Battleship(Ship):
    """4-deck battleship."""
    def __init__(self, coords):
        super().__init__(4, coords)

    def get_type(self):
        return "Battleship"


class Destroyer(Ship):
    """2-deck destroyer."""
    def __init__(self, coords):
        super().__init__(2, coords)

    def get_type(self):
        return "Destroyer"


class Submarine(Ship):
    """1-deck submarine."""
    def __init__(self, coords):
        super().__init__(1, coords)

    def get_type(self):
        return "Submarine"


def create_ship(size, coords):
    """Factory function: creates the right subclass based on size."""
    if size == 4:
        return Battleship(coords)
    elif size == 2:
        return Destroyer(coords)
    elif size == 1:
        return Submarine(coords)
    else:
        return Ship(size, coords)
