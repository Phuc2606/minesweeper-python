# Minesweeper Python

A simple implementation of the classic **Minesweeper game** using Python.

## Introduction
This project recreates the classic Minesweeper game where the player must reveal all safe cells without triggering mines. The game uses a Depth-First Search (DFS) algorithm to automatically reveal adjacent empty cells.

## Features
- Random mine generation
- Flag system to mark suspected mines
- DFS algorithm to reveal empty areas
- Basic GUI interface
- Classic Minesweeper gameplay

## Project Structure
```
minesweeper-python
│
├── main.py        # Entry point to run the game
├── gui.py         # Graphical User Interface
├── game_logic.py  # Main game logic (mine generation, DFS reveal, flag handling)
└── README.md      # Project documentation
```

## Algorithm Used

### Depth First Search (DFS)

When a player clicks a cell that has **0 mines around it**, the game will automatically reveal all adjacent cells until it reaches cells that have numbers.

Pseudo logic:
```
function reveal(cell):
if cell is visited:
return

mark cell as visited
reveal cell

if cell has 0 adjacent mines:
    for each neighbor:
        reveal(neighbor)
```
This algorithm helps open large empty areas quickly, just like the original Minesweeper game.

## How to Run

1. Install Python

2. Clone the repository: git clone https://github.com/Phuc2606/minesweeper-python.git

3. Run the game: python main.py


## Team Contributions
- Game logic implementation
- DFS algorithm for auto-reveal
- GUI design
- Testing and bug fixing

