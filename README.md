# Pac-Man Classic

A Python and Pygame implementation of the classic maze-chase game. Clear the pellets,
avoid the ghosts, and use power pellets to turn the tables.

## Features

- Two maze layouts that alternate as the level increases
- Blinky, Pinky, Inky, and Clyde with distinct movement behavior
- Scatter, chase, freight, and spawn ghost modes
- Regular pellets and power pellets
- Bonus fruit and 5 starting lives
- Score, level, and life tracking
- Maze transitions, flashing level-clear effects, and pause support

## Requirements

- Python 3.9 or newer
- Pygame 2.5.0 or newer
- NumPy 1.26.0 or newer

## Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/Ifaz2611/Pacman_Classic.git
cd Pacman_Classic
```

Create and activate a virtual environment:

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Play

Start the game from the project root:

```bash
python main.py
```

The game opens a 448 x 576-pixel window. Close the window to exit.

## Controls

| Key | Action |
|---|---|
| Arrow keys | Move Pac-Man |
| Space | Pause or resume |

## How to Play

Eat every pellet in the maze to advance to the next level. The layout alternates
between two mazes as levels increase.

- Normal pellets increase the score.
- Power pellets temporarily make ghosts vulnerable.
- Eating a vulnerable ghost sends it back toward the ghost home.
- Bonus fruit appears during a level and is worth extra points.
- Contact with an active ghost costs a life.
- The game continues until all 5 lives are lost.

## Project Structure

```text
Pacman_Complete/
├── main.py                  # Application entry point
├── requirements.txt         # Python dependencies
├── pacman/
│   ├── game.py              # Main loop, scoring, lives, and level flow
│   ├── pacman.py            # Pac-Man movement and pellet collisions
│   ├── ghosts.py            # Ghost entities and shared ghost behavior
│   ├── modes.py             # Scatter, chase, freight, and spawn modes
│   ├── nodes.py             # Maze graph and portal connections
│   ├── pellets.py           # Pellet collections and power pellets
│   ├── fruit.py             # Bonus fruit behavior
│   ├── sprites.py           # Sprite-sheet image handling
│   ├── text.py              # Score, level, and status text
│   ├── mazedata.py          # Maze-specific layout and spawn data
│   ├── constants.py         # Screen, color, direction, and path constants
│   ├── assets/              # Spritesheets and font
│   └── data/                # Maze and rotation data files
└── README.md
```
