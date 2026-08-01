board = ["1", "2", "3","4", "5", "6","7", "8", "9"]

current_player = "X"


def print_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("---------")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("---------")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()


def check_winner():

    winning_combinations = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for combination in winning_combinations:

        if (board[combination[0]] == board[combination[1]] and
            board[combination[1]] == board[combination[2]]):

            return True

    return False


def check_draw():

    for space in board:
        if space not in ["X", "O"]:
            return False

    return True


while True:

    print_board()

    player_move = input(
        f"Player {current_player}, choose a position (1-9): "
    )

    # Check if input is a number
    if not player_move.isdigit():
        print("Please enter a number.")
        continue

    position = int(player_move) - 1

    # Check position range
    if position < 0 or position > 8:
        print("Please choose a position between 1 and 9.")
        continue

    # Check if position is already used
    if board[position] in ["X", "O"]:
        print("Position is not available. Choose another position.")
        continue

    # Add player's symbol
    board[position] = current_player


    # Check winner
    if check_winner():
        print_board()
        print(f"🎉 Player {current_player} wins!")
        break


    # Check draw
    if check_draw():
        print_board()
        print("🤝 It's a draw!")
        break


    # Change player
    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"