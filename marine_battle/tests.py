"""tests.py — unit tests (both members)"""

import unittest
from ship import Ship, Battleship, Destroyer, Submarine, create_ship
from board import Board
from utils import validate_coordinate, hit_history, get_accuracy


class TestShips(unittest.TestCase):

    def test_battleship_size(self):
        ship = Battleship([(0, 0), (0, 1), (0, 2), (0, 3)])
        self.assertEqual(ship.size, 4)

    def test_battleship_type(self):
        ship = Battleship([(0, 0), (0, 1), (0, 2), (0, 3)])
        self.assertEqual(ship.get_type(), "Battleship")

    def test_submarine_is_ship(self):
        """Submarine inherits from Ship."""
        ship = Submarine([(5, 5)])
        self.assertIsInstance(ship, Ship)

    def test_ship_not_sunk_at_start(self):
        ship = Destroyer([(2, 2), (2, 3)])
        self.assertFalse(ship.is_sunk())

    def test_ship_sunk_after_all_hits(self):
        ship = Destroyer([(2, 2), (2, 3)])
        ship.receive_hit(2, 2)
        ship.receive_hit(2, 3)
        self.assertTrue(ship.is_sunk())

    def test_factory_returns_battleship(self):
        ship = create_ship(4, [(0, 0), (0, 1), (0, 2), (0, 3)])
        self.assertIsInstance(ship, Battleship)


class TestBoard(unittest.TestCase):

    def setUp(self):
        self.board = Board()

    def test_place_ship_success(self):
        result = self.board.place_ship(0, 0, 3, True)
        self.assertTrue(result)

    def test_place_ship_too_close_fails(self):
        self.board.place_ship(0, 0, 3, True)
        result = self.board.place_ship(0, 3, 2, True)  # adjacent — not allowed
        self.assertFalse(result)

    def test_shoot_miss(self):
        result = self.board.shoot(9, 9)
        self.assertEqual(result, 'miss')

    def test_shoot_sunk(self):
        self.board.place_ship(3, 3, 1, True)
        result = self.board.shoot(3, 3)
        self.assertEqual(result, 'sunk')

    def test_shoot_repeat(self):
        self.board.shoot(0, 0)
        result = self.board.shoot(0, 0)
        self.assertEqual(result, 'repeat')

    def test_all_sunk(self):
        self.board.place_ship(0, 0, 1, True)
        self.board.shoot(0, 0)
        self.assertTrue(self.board.all_sunk())


class TestUtils(unittest.TestCase):

    def test_valid_coordinate(self):
        self.assertTrue(validate_coordinate('A5'))
        self.assertTrue(validate_coordinate('j9'))

    def test_invalid_coordinate(self):
        self.assertFalse(validate_coordinate('Z5'))
        self.assertFalse(validate_coordinate('A10'))
        self.assertFalse(validate_coordinate(''))

    def test_hit_history_generator(self):
        history = [
            {'player': 'A', 'shot': 'A0', 'result': 'miss'},
            {'player': 'A', 'shot': 'B1', 'result': 'hit'},
            {'player': 'B', 'shot': 'C2', 'result': 'sunk'},
        ]
        hits = list(hit_history(history))
        self.assertEqual(len(hits), 2)

    def test_accuracy(self):
        history = [
            {'player': 'Alice', 'result': 'hit'},
            {'player': 'Alice', 'result': 'miss'},
        ]
        self.assertEqual(get_accuracy(history, 'Alice'), 50.0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
