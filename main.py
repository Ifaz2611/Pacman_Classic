"""Entry point for the Pacman game."""

from pacman import GameController

if __name__ == "__main__":
    game = GameController()
    game.startGame()
    while True:
        game.update()
