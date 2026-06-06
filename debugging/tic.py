#!/usr/bin/python3

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def check_winner(board, player):
    # rows
    for row in board:
        if row.count(player) == 3:
            return True

    # columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] == player:
            return True

    # diagonals
    if board[0][0] == board[1][1] == board[2][2] == player:
        return True

    if board[0][2] == board[1][1] == board[2][0] == player:
        return True

    return False


def tic_tac_toe():
    board = [[" " for _ in range(3)] for _ in range(3)]
    player = "X"

    while True:
        print_board(board)

        try:
            row = int(input(f"Enter row (0-2) for player {player}: "))
            col = int(input(f"Enter column (0-2) for player {player}: "))

            # validation range
            if row not in range(3) or col not in range(3):
                print("Invalid position. Try again.")
                continue

        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue

        if board[row][col] != " ":
            print("That spot is already taken! Try again.")
            continue

        board[row][col] = player

        if check_winner(board, player):
            print_board(board)
            print("Player " + player + " wins!")
            break

        # switch player
        player = "O" if player == "X" else "X"


tic_tac_toe()
