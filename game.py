import tkinter as tk
from tkinter import messagebox


def rungame():
    root = tk.Tk()
    root.title("Tic Tac Toe")
    root.resizable(False, False)

    current_player = "X"
    board = [""] * 9
    buttons = []

    def check_winner():
        win_patterns = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]

        for a, b, c in win_patterns:
            if board[a] == board[b] == board[c] != "":
                return board[a]

        if "" not in board:
            return "Draw"

        return None

    def reset_game():
        nonlocal current_player

        current_player = "X"

        for i in range(9):
            board[i] = ""
            buttons[i]["text"] = ""

        label.config(text="Turn: X")

    def button_click(index):
        nonlocal current_player

        if board[index] == "":
            board[index] = current_player
            buttons[index]["text"] = current_player

            winner = check_winner()

            if winner == "X":
                messagebox.showinfo("Winner", "Player X Wins!")
                reset_game()

            elif winner == "O":
                messagebox.showinfo("Winner", "Player O Wins!")
                reset_game()

            elif winner == "Draw":
                messagebox.showinfo("Game Over", "It's a Draw!")
                reset_game()

            else:
                current_player = "O" if current_player == "X" else "X"
                label.config(text=f"Turn: {current_player}")

    label = tk.Label(
        root,
        text="Turn: X",
        font=("Arial", 18)
    )
    label.grid(row=0, column=0, columnspan=3, pady=10)

    for i in range(9):
        btn = tk.Button(
            root,
            text="",
            font=("Arial", 30),
            width=5,
            height=2,
            command=lambda i=i: button_click(i)
        )

        btn.grid(row=i // 3 + 1, column=i % 3)
        buttons.append(btn)

    reset_btn = tk.Button(
        root,
        text="Restart",
        font=("Arial", 14),
        command=reset_game
    )

    reset_btn.grid(row=4, column=0, columnspan=3, pady=10)

    root.mainloop()


if __name__ == "__main__":
    rungame()