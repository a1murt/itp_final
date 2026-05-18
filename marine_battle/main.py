from player import HumanPlayer, BotPlayer
from game import Game


def menu():
    while True:
        print("\n=== BATTLESHIP ===")
        print("1 — New game (2 players)")
        print("2 — Play against bot")
        print("3 — Load saved game")
        print("0 — Exit")

        c = input("> ").strip()

        if c == '1':
            name1 = input("Player 1 name: ").strip() or "Player1"
            name2 = input("Player 2 name: ").strip() or "Player2"
            p1 = HumanPlayer(name1)
            p2 = HumanPlayer(name2)
            p1.setup_fleet()
            p2.setup_fleet()
            Game(p1, p2).run()

        elif c == '2':
            name = input("Your name: ").strip() or "Player"
            p1 = HumanPlayer(name)
            p2 = BotPlayer("Bot")
            p1.setup_fleet()
            p2.setup_fleet()
            Game(p1, p2).run()

        elif c == '3':
            game = Game.load()
            if game is None:
                print("No saved game found.")
            else:
                game.run()

        elif c == '0':
            print("Goodbye!")
            break


if __name__ == '__main__':
    menu()
