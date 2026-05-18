import random
from board import Board, SIZE
from utils import validate_coordinate


class Player:

    def __init__(self, name):
        self.name = name
        self.board = Board()

    def setup_fleet(self):
        raise NotImplementedError

    def get_shot(self):
        raise NotImplementedError


class HumanPlayer(Player):

    def setup_fleet(self):
        self.board.place_random_fleet()

    def get_shot(self):
        while True:
            raw = input("Your shot (e.g. A5): ").strip().upper()
            if not validate_coordinate(raw):
                print("Invalid format. Example: B3")
                continue
            row = ord(raw[0]) - 65
            col = int(raw[1])
            return row, col


class BotPlayer(Player):

    def __init__(self, name):
        super().__init__(name)
        self.already_shot = set()

    def setup_fleet(self):
        self.board.place_random_fleet()

    def get_shot(self):
        while True:
            row = random.randint(0, SIZE - 1)
            col = random.randint(0, SIZE - 1)
            if (row, col) not in self.already_shot:
                self.already_shot.add((row, col))
                return row, col
