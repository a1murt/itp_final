"""board.py — game board (Member 1)"""

import random
from ship import create_ship

SIZE = 10
SHIP_SIZES = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]


class Board:

    def __init__(self):
        self.grid = [['.' ] * SIZE for _ in range(SIZE)]
        self.ships = []

    def _fits(self, row, col, size, horizontal):
        for i in range(size):
            r = row if horizontal else row + i
            c = col + i if horizontal else col
            if r < 0 or c < 0 or r >= SIZE or c >= SIZE:
                return False
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < SIZE and 0 <= nc < SIZE:
                        if self.grid[nr][nc] == 'S':
                            return False
        return True

    def place_ship(self, row, col, size, horizontal):
        if not self._fits(row, col, size, horizontal):
            return False
        coords = []
        for i in range(size):
            r = row if horizontal else row + i
            c = col + i if horizontal else col
            self.grid[r][c] = 'S'
            coords.append((r, c))
        self.ships.append(create_ship(size, coords))
        return True

    def place_random_fleet(self):
        for size in SHIP_SIZES:
            while True:
                r = random.randint(0, SIZE - 1)
                c = random.randint(0, SIZE - 1)
                h = random.choice([True, False])
                if self.place_ship(r, c, size, h):
                    break

    def shoot(self, row, col):
        cell = self.grid[row][col]
        if cell in ('X', 'o'):
            return 'repeat'
        if cell == 'S':
            self.grid[row][col] = 'X'
            ship = self._find_ship(row, col)
            if ship:
                ship.receive_hit(row, col)
                if ship.is_sunk():
                    self._mark_around(ship)
                    return 'sunk'
            return 'hit'
        self.grid[row][col] = 'o'
        return 'miss'

    def _find_ship(self, row, col):
        for ship in self.ships:
            for r, c in ship.coords:
                if r == row and c == col:
                    return ship
        return None

    def _mark_around(self, ship):
        for r, c in ship.coords:
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < SIZE and 0 <= nc < SIZE:
                        if self.grid[nr][nc] == '.':
                            self.grid[nr][nc] = 'o'

    def all_sunk(self):
        return all(ship.is_sunk() for ship in self.ships)

    def display(self, hide_ships=False):
        """Prints the board."""
        print('   ' + ' '.join(str(i) for i in range(SIZE)))
        for i, row in enumerate(self.grid):
            cells = ['.' if hide_ships and c == 'S' else c for c in row]
            print(chr(65 + i) + '  ' + ' '.join(cells))

    def __iter__(self):
        """Iterator over ships on the board."""
        return iter(self.ships)
