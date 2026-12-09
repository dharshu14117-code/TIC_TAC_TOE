
import tkinter as tk
from tkinter import messagebox
import math

# Game settings
HUMAN = "X"
AI = "O"

board = [" " for _ in range(9)]
buttons = []

human_score = 0
ai_score = 0
draw_score = 0


# Winning combinations
WINNING_COMBINATIONS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]


# Check winner
def check_winner():
    for a, b, c in WINNING_COMBINATIONS:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    if " " not in board:
        return "Draw"

    return None


# Minimax with Alpha-Beta Pruning
def minimax(is_maximizing, alpha, beta):

    result = check_winner()

    if result == AI:
        return 1
    if result == HUMAN:
        return -1
    if result == "Draw":
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = AI
                score = minimax(False, alpha, beta)
                board[i] = " "

                best_score = max(best_score, score)
                alpha = max(alpha, best_score)

                if beta <= alpha:
                    break

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = HUMAN
                score = minimax(True, alpha, beta)
                board[i] = " "

                best_score = min(best_score, score)
                beta = min(beta, best_score)

                if beta <= alpha:
                    break

        return best_score


# Find best AI move
def best_move():
    best_score = -math.inf
    move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = AI
            score = minimax(False, -math.inf, math.inf)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    return move


# Update score display
def update_score():
    score_label.config(
        text=f"YOU: {human_score}     AI: {ai_score}     DRAW: {draw_score}"
    )


# End game
def finish_game(result):
    global human_score, ai_score, draw_score

    if result == HUMAN:
        human_score += 1
        message = "Congratulations! You Win!"
    elif result == AI:
        ai_score += 1
        message = "AI Wins! Try Again!"
    else:
        draw_score += 1
        message = "It's a Draw!"

    update_score()

    messagebox.showinfo("Game Over", message)
    reset_game()


# Human move
def human_move(position):

    if board[position] != " ":
        return

    board[position] = HUMAN
    buttons[position].config(
        text=HUMAN, fg="#38BDF8", state="disabled"
    )

    result = check_winner()

    if result:
        finish_game(result)
        return

    status_label.config(text="AI is thinking...")

    root.after(300, ai_move)


# AI move
def ai_move():

    move = best_move()

    if move is not None:
        board[move] = AI

        buttons[move].config(
            text=AI, fg="#F472B6", state="disabled"
        )

    result = check_winner()

    if result:
        finish_game(result)
    else:
        status_label.config(text="Your Turn! Select a Box.")


# Reset game
def reset_game():
    global board

    board = [" " for _ in range(9)]

    for button in buttons:
        button.config(
            text="",
            state="normal",
            bg="#334155"
        )

    status_label.config(text="Your Turn! Select a Box.")


# Reset scores
def reset_scores():
    global human_score, ai_score, draw_score

    human_score = 0
    ai_score = 0
    draw_score = 0

    update_score()
    reset_game()


# Main window
root = tk.Tk()
root.title("AI Tic Tac Toe")
root.geometry("430x570")
root.configure(bg="#0F172A")
root.resizable(False, False)


# Title
title_label = tk.Label(
    root,
    text="TIC TAC TOE",
    font=("Arial", 25, "bold"),
    bg="#0F172A",
    fg="white"
)
title_label.pack(pady=20)


# Subtitle
subtitle = tk.Label(
    root,
    text="MINIMAX + ALPHA-BETA PRUNING",
    font=("Arial", 10, "bold"),
    bg="#0F172A",
    fg="#94A3B8"
)
subtitle.pack()


# Score
score_label = tk.Label(
    root,
    text="YOU: 0     AI: 0     DRAW: 0",
    font=("Arial", 13, "bold"),
    bg="#0F172A",
    fg="#FACC15"
)
score_label.pack(pady=20)


# Status
status_label = tk.Label(
    root,
    text="Your Turn! Select a Box.",
    font=("Arial", 12),
    bg="#0F172A",
    fg="white"
)
status_label.pack(pady=10)


# Game board
game_frame = tk.Frame(root, bg="#0F172A")
game_frame.pack(pady=15)

for i in range(9):
    button = tk.Button(
        game_frame,
        text="",
        font=("Arial", 28, "bold"),
        width=5,
        height=2,
        bg="#334155",
        fg="white",
        activebackground="#475569",
        relief="flat",
        command=lambda i=i: human_move(i)
    )

    button.grid(
        row=i // 3,
        column=i % 3,
        padx=5,
        pady=5
    )

    buttons.append(button)


# Restart button
restart_button = tk.Button(
    root,
    text="RESTART GAME",
    font=("Arial", 12, "bold"),
    bg="#2563EB",
    fg="white",
    width=20,
    command=reset_game
)
restart_button.pack(pady=12)


# Reset score button
score_button = tk.Button(
    root,
    text="RESET SCORES",
    font=("Arial", 10),
    bg="#475569",
    fg="white",
    width=20,
    command=reset_scores
)
score_button.pack()


# Start application
root.mainloop()
