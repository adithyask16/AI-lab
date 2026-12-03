board = [" "] * 9

def show():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

def winner(p):
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] == p:
            return True

    return False

player = "X"

for turn in range(9):
    show()

    while True:
        move = input(f"Player {player}, choose position (1-9): ")

        if move.isdigit() and 1 <= int(move) <= 9 and board[int(move)-1] == " ":
            break

        print("Invalid or taken. Try again.")

    board[int(move)-1] = player

    if winner(player):
        show()
        print(f"Player {player} wins!")
        break

    player = "O" if player == "X" else "X"

else:
    show()
    print("It's a draw!")