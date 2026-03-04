import tkinter as tk
from tkinter import messagebox
from game_logic import GameLogic

class MineSweeperGUI:
    def __init__(self, size, mines):
        self.root = tk.Tk()
        self.root.title("Minesweeper")
        self.flag_image = tk.PhotoImage(file="flag.png") # Load flag image
        self.game = GameLogic(size, mines)
        self.size = size
        self.buttons = [[None for _ in range(size)] for _ in range(size)] # Button references

        self.create_buttons()
    
    #------------------------------------------
    # Get color for numbers (1-8)
    #------------------------------------------
    def get_number_color(self, number):
        colors = {
        1: "blue",
        2: "green",
        3: "red",
        4: "navy",
        5: "brown",
        6: "turquoise",
        7: "black",
        8: "gray"
        }
        return colors.get(number, "black")

    #------------------------------------------
    # Create buttons
    # -----------------------------------------
    def create_buttons(self):
        for r in range(self.size):
            for c in range(self.size):
                btn = tk.Button(self.root, width=2, height=1, command=lambda r=r, c=c: self.click(r, c)) # Left-click
                btn.bind("<Button-3>", lambda e, r=r, c=c: self.flag(r, c)) # Right-click(flag)
                btn.grid(row=r, column=c) #
                self.buttons[r][c] = btn

    #------------------------------------------
    # Left-click handler: reveal cell
    #------------------------------------------
    def click(self, r, c):
        if self.game.flagged[r][c] or self.game.revealed[r][c]:
            return

        if self.game.board[r][c] == -1:
            self.buttons[r][c].config(text="*", bg="red")
            self.game_over()
            return

        if self.game.board[r][c] == 0:
            self.game.dfs(r, c)
        else:
            self.game.revealed[r][c] = True

        self.update_board()

        if self.game.check_win():
            messagebox.showinfo("Win", "Congratulations! You won!")
            self.root.destroy()

    #------------------------------------------
    # Right-click handler: flag/unflag cell
    #------------------------------------------
    def flag(self, r, c):
        if self.game.revealed[r][c]:
            return
        self.game.flagged[r][c] = not self.game.flagged[r][c]
        self.buttons[r][c].config(image = self.flag_image if self.game.flagged[r][c] else "", relief="flat", bd = 1)

    #------------------------------------------
    # Update button states
    #------------------------------------------
    def update_board(self):
        for r in range(self.size):
            for c in range(self.size):
                if self.game.revealed[r][c]:
                    val = self.game.board[r][c]
                    if val > 0:
                        self.buttons[r][c].config(text=str(val), fg=self.get_number_color(val), bg="lightgrey", font=("Arial", 10, "bold"))
                    else:
                        self.buttons[r][c].config(text="", bg="lightgrey", state="disabled")

    #------------------------------------------
    # Game over: reveal all mines and show message
    #------------------------------------------
    def game_over(self):
        for r in range(self.size):
            for c in range(self.size):
                if self.game.board[r][c] == -1:
                    self.buttons[r][c].config(text="*", bg="red")
        messagebox.showinfo("Game Over", "You hit a mine!")
        self.root.destroy()