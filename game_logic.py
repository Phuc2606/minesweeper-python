import random

class GameLogic:
    def __init__(self, size, mines):
        self.size = size # Board size
        self.mines = mines # Number of mines

        self.board = [[0 for _ in range(size)] for _ in range(size)] 
        self.revealed = [[False for _ in range(size)] for _ in range(size)]
        self.flagged = [[False for _ in range(size)] for _ in range(size)] # Flagged cells

        self.create_board()

    #------------------------------------------
    # Create game board with mines and numbers
    #------------------------------------------
    def create_board(self):
        count = 0 # Number of mines placed
        while count < self.mines:
            r = random.randint(0, self.size - 1)
            c = random.randint(0, self.size - 1)

            if self.board[r][c] != -1:
                self.board[r][c] = -1
                count += 1
        # Calculate non-mine cell values        
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c] == -1:
                    continue
                mines_count = 0
                for dr in [-1, 0, 1]:
                    for dc in [-1, 0, 1]:
                        nr = r + dr
                        nc = c + dc
                        if 0 <= nr < self.size and 0 <= nc < self.size:
                            if self.board[nr][nc] == -1:
                                mines_count += 1
                self.board[r][c] = mines_count

    #---------------------------------------------------------------
    # DFS funtion to check adjacent cells when a 0 cell is revealed
    #---------------------------------------------------------------
    def dfs(self, r, c):
        if r < 0 or r >= self.size or c < 0 or c >= self.size:
            return
        if self.revealed[r][c] or self.flagged[r][c]:
            return
        if self.board[r][c] == -1:
            return
        # Mark cell as revealed
        self.revealed[r][c] = True

        if self.board[r][c] > 0:
            return
        # If cell = 0 -> check neighbors
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr != 0 or dc != 0:
                    self.dfs(r + dr, c + dc)

    #------------------------------------------
    # Check win condition: all non-mine cells revealed
    #------------------------------------------
    def check_win(self):
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c] != -1 and not self.revealed[r][c]:
                    return False
        return True