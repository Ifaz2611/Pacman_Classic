# Pacman

A Pac-Man clone built with [pygame](https://www.pygame.org/). Features two mazes, four ghosts
(Blinky, Pinky, Inky, Clyde) with scatter/chase modes, power pellets, fruit bonuses, lives,
score/level tracking, and pause support.

## Requirements

- Python 3.9+
- pygame
- numpy

## Installation

```bash
pip install -r requirements.txt
```

## Running

```bash
python main.py
```

## Controls

| Key | Action        |
|-----|---------------|
| Arrow keys | Move Pac-Man |
| Space | Pause / resume |

## Project structure

```
├── main.py              # Entry point
├── pacman/              # Game package
│   ├── game.py          # GameController: main loop, scoring, level logic
│   ├── pacman.py        # Pac-Man entity
│   ├── ghosts.py        # Ghost entities and GhostGroup
│   ├── modes.py         # Scatter/chase/freight mode controller
│   ├── nodes.py         # Maze node graph
│   ├── pellets.py       # Pellets and power pellets
│   ├── fruit.py         # Bonus fruit
│   ├── sprites.py       # Sprite sheet rendering
│   ├── text.py          # Score / level / message text
│   ├── mazedata.py      # Maze definitions (portals, spawn points)
│   ├── constants.py     # Game constants and asset/data paths
│   ├── assets/          # Spritesheets and font
│   └── data/            # Maze layout text files
├── requirements.txt
└── README.md
```
