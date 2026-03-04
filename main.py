import random
from gui import MineSweeperGUI

if __name__ == "__main__":
    size = int(input("Enter board size: "))
    difficulty = random.uniform(0.12, 0.18)
    mines = max(1, int(size * size * difficulty))

    print(f"Board size: {size}x{size}, Mines: {mines}")

    game = MineSweeperGUI(size, mines)
    # Print Board for testing DFS function and mine placement
    print("\nBoard:")
    for r in range(size):
        for c in range(size):
            if game.game.board[r][c] == -1:
                print("*", end=" ")
            else:
                print(game.game.board[r][c], end=" ")
        print()

    print("Starting game...")
    game.root.mainloop()
    print("Game ended!")