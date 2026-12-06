# Program 1(a) : Implement Tic-Tac-Toe Game
# Two players X and O play alternately on a 3x3 board.
# Plain game logic is used, no standard search algorithm.

board = [' '] * 9

WINNING_LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8),    # rows
                 (0, 3, 6), (1, 4, 7), (2, 5, 8),    # columns
                 (0, 4, 8), (2, 4, 6)]               # diagonals


def display():
    print()
    for r in range(3):
        print('  ' + ' | '.join(board[3 * r: 3 * r + 3]))
        if r != 2:
            print(' ---+---+---')
    print()


def is_winner(player):
    for a, b, c in WINNING_LINES:
        if board[a] == board[b] == board[c] == player:
            return True
    return False


def is_full():
    return ' ' not in board


def play():
    player = 'X'
    print("TIC-TAC-TOE : cells are numbered 1 to 9")
    display()
    while True:
        move = int(input("Player " + player + ", enter cell (1-9) : "))
        if move < 1 or move > 9 or board[move - 1] != ' ':
            print("Invalid move, please try again.")
            continue
        board[move - 1] = player
        display()
        if is_winner(player):
            print("Player " + player + " wins the game.")
            break
        if is_full():
            print("The game is a draw.")
            break
        player = 'O' if player == 'X' else 'X'


play()
