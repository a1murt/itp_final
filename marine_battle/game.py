import json
import csv
import os
from datetime import datetime

from player import HumanPlayer, BotPlayer
from board import Board
from utils import hit_history, get_accuracy

SAVE_FILE = 'save.json'


class Game:
    def __init__(self, player1, player2):
        self.p1 = player1
        self.p2 = player2
        self.turn = 0
        self.history = []

    def run(self):
        while True:
            if self.turn % 2 == 0:
                attacker, defender = self.p1, self.p2
            else:
                attacker, defender = self.p2, self.p1

            print(f"\n=== Turn: {attacker.name} ===")
            print("Enemy board:")
            defender.board.display(hide_ships=True)
            print("Your board:")
            attacker.board.display()

            if isinstance(attacker, HumanPlayer):
                cmd = input("Coordinate (or 'save' / 'quit'): ").strip().lower()
                if cmd == 'save':
                    self.save()
                    continue
                if cmd == 'quit':
                    self.save()
                    return

            row, col = attacker.get_shot()
            result = defender.board.shoot(row, col)

            if result == 'repeat':
                print("Already fired here!")
                continue

            shot_str = chr(65 + row) + str(col)
            self.history.append({
                'time':   datetime.now().strftime('%H:%M:%S'),
                'player': attacker.name,
                'shot':   shot_str,
                'result': result,
            })

            if result == 'sunk':
                print("Sunk!")
            elif result == 'hit':
                print("Hit!")
            else:
                print("Miss!")
                self.turn += 1

            if defender.board.all_sunk():
                print(f"\n🏆 {attacker.name} wins!")
                self._show_stats()
                self._remove_save()
                return

    def _show_stats(self):
        print("\n--- Statistics ---")
        for player in [self.p1, self.p2]:
            acc = get_accuracy(self.history, player.name)
            print(f"{player.name}: accuracy {acc}%")

        hits = list(hit_history(self.history))
        print(f"Total hits: {len(hits)}")

        ans = input("Save history to CSV? (y/n): ").strip().lower()
        if ans == 'y':
            self.export_csv()

    def save(self):
        state = {
            'p1_name':  self.p1.name,
            'p2_name':  self.p2.name,
            'p1_grid':  self.p1.board.grid,
            'p2_grid':  self.p2.board.grid,
            'turn':     self.turn,
            'history':  self.history,
        }
        with open(SAVE_FILE, 'w', encoding='utf-8') as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
        print("Game saved.")

    @classmethod
    def load(cls):
        if not os.path.exists(SAVE_FILE):
            return None
        with open(SAVE_FILE, encoding='utf-8') as f:
            state = json.load(f)
        p1 = HumanPlayer(state['p1_name'])
        p2 = HumanPlayer(state['p2_name'])
        p1.board.grid = state['p1_grid']
        p2.board.grid = state['p2_grid']
        game = cls(p1, p2)
        game.turn = state['turn']
        game.history = state['history']
        return game

    def export_csv(self, filename='history.csv'):
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(['#', 'time', 'player', 'shot', 'result'])
            for i, h in enumerate(self.history, 1):
                w.writerow([i, h['time'], h['player'], h['shot'], h['result']])
        print(f"History saved to {filename}")

    def _remove_save(self):
        if os.path.exists(SAVE_FILE):
            os.remove(SAVE_FILE)
