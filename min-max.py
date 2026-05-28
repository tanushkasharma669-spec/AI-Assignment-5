import math
import random
import time

# -----------------------------------------
# TIC TAC TOE BOARD FUNCTIONS
# -----------------------------------------

def make_board():
    return [' '] * 9


def print_board(board):
    print()
    for i in range(3):
        row = board[i * 3:i * 3 + 3]
        print(f" {row[0]} | {row[1]} | {row[2]} ")
        if i < 2:
            print("---+---+---")
    print()


def get_moves(board):
    return [i for i in range(9) if board[i] == ' ']


def is_full(board):
    return ' ' not in board


def get_winner(board):
    winning_positions = [
        [0,1,2], [3,4,5], [6,7,8],   # rows
        [0,3,6], [1,4,7], [2,5,8],   # columns
        [0,4,8], [2,4,6]             # diagonals
    ]

    for line in winning_positions:
        a, b, c = line
        if board[a] == board[b] == board[c] != ' ':
            return board[a]

    return None


def is_terminal(board):
    return get_winner(board) is not None or is_full(board)


# -----------------------------------------
# 1. MINIMAX
# -----------------------------------------

minimax_nodes = 0

def minimax(board, is_maximizing):
    global minimax_nodes
    minimax_nodes += 1

    winner = get_winner(board)

    if winner == 'X':
        return 1

    if winner == 'O':
        return -1

    if is_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf

        for move in get_moves(board):
            board[move] = 'X'

            score = minimax(board, False)

            board[move] = ' '

            best_score = max(best_score, score)

        return best_score

    else:
        best_score = math.inf

        for move in get_moves(board):
            board[move] = 'O'

            score = minimax(board, True)

            board[move] = ' '

            best_score = min(best_score, score)

        return best_score


def best_move_minimax(board):
    global minimax_nodes
    minimax_nodes = 0

    best_score = -math.inf
    best_move = None

    for move in get_moves(board):
        board[move] = 'X'

        score = minimax(board, False)

        board[move] = ' '

        if score > best_score:
            best_score = score
            best_move = move

    return best_move


# -----------------------------------------
# 2. ALPHA-BETA PRUNING
# -----------------------------------------

alpha_beta_nodes = 0

def alpha_beta(board, is_maximizing, alpha, beta):
    global alpha_beta_nodes
    alpha_beta_nodes += 1

    winner = get_winner(board)

    if winner == 'X':
        return 1

    if winner == 'O':
        return -1

    if is_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf

        for move in get_moves(board):
            board[move] = 'X'

            score = alpha_beta(board, False, alpha, beta)

            board[move] = ' '

            best_score = max(best_score, score)

            alpha = max(alpha, best_score)

            # prune branch
            if beta <= alpha:
                break

        return best_score

    else:
        best_score = math.inf

        for move in get_moves(board):
            board[move] = 'O'

            score = alpha_beta(board, True, alpha, beta)

            board[move] = ' '

            best_score = min(best_score, score)

            beta = min(beta, best_score)

            # prune branch
            if beta <= alpha:
                break

        return best_score


def best_move_alpha_beta(board):
    global alpha_beta_nodes
    alpha_beta_nodes = 0

    best_score = -math.inf
    best_move = None

    for move in get_moves(board):
        board[move] = 'X'

        score = alpha_beta(board, False, -math.inf, math.inf)

        board[move] = ' '

        if score > best_score:
            best_score = score
            best_move = move

    return best_move


# -----------------------------------------
# 3. HEURISTIC ALPHA-BETA
# -----------------------------------------

heuristic_nodes = 0

def heuristic(board):
    score = 0

    lines = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for line in lines:
        values = [board[i] for i in line]

        x_count = values.count('X')
        o_count = values.count('O')

        if o_count == 0:
            score += x_count

        if x_count == 0:
            score -= o_count

    return score


def heuristic_alpha_beta(board, is_maximizing, alpha, beta, depth):
    global heuristic_nodes
    heuristic_nodes += 1

    winner = get_winner(board)

    if winner == 'X':
        return 100

    if winner == 'O':
        return -100

    if is_full(board):
        return 0

    if depth == 0:
        return heuristic(board)

    if is_maximizing:
        best_score = -math.inf

        for move in get_moves(board):
            board[move] = 'X'

            score = heuristic_alpha_beta(
                board,
                False,
                alpha,
                beta,
                depth - 1
            )

            board[move] = ' '

            best_score = max(best_score, score)

            alpha = max(alpha, best_score)

            if beta <= alpha:
                break

        return best_score

    else:
        best_score = math.inf

        for move in get_moves(board):
            board[move] = 'O'

            score = heuristic_alpha_beta(
                board,
                True,
                alpha,
                beta,
                depth - 1
            )

            board[move] = ' '

            best_score = min(best_score, score)

            beta = min(beta, best_score)

            if beta <= alpha:
                break

        return best_score


def best_move_heuristic(board, depth=4):
    global heuristic_nodes
    heuristic_nodes = 0

    best_score = -math.inf
    best_move = None

    for move in get_moves(board):
        board[move] = 'X'

        score = heuristic_alpha_beta(
            board,
            False,
            -math.inf,
            math.inf,
            depth
        )

        board[move] = ' '

        if score > best_score:
            best_score = score
            best_move = move

    return best_move


# -----------------------------------------
# 4. MONTE CARLO TREE SEARCH
# -----------------------------------------

def simulate_random_game(board, current_player):
    temp_board = board[:]

    while not is_terminal(temp_board):
        move = random.choice(get_moves(temp_board))

        temp_board[move] = current_player

        if current_player == 'X':
            current_player = 'O'
        else:
            current_player = 'X'

    winner = get_winner(temp_board)

    if winner == 'X':
        return 1

    if winner == 'O':
        return -1

    return 0


def best_move_mcts(board, simulations=500):
    moves = get_moves(board)

    move_scores = {}
    move_visits = {}

    for move in moves:
        move_scores[move] = 0
        move_visits[move] = 0

    for _ in range(simulations):
        move = random.choice(moves)

        temp_board = board[:]
        temp_board[move] = 'X'

        result = simulate_random_game(temp_board, 'O')

        move_scores[move] += result
        move_visits[move] += 1

    best_move = None
    best_average = -math.inf

    for move in moves:
        average_score = move_scores[move] / move_visits[move]

        if average_score > best_average:
            best_average = average_score
            best_move = move

    return best_move


# -----------------------------------------
# DEMO FUNCTION
# -----------------------------------------

def run_algorithm(name, move_function, board):
    print("\n" + "=" * 45)
    print(name)
    print("=" * 45)

    current_board = board[:]

    print("\nBoard Before Move:")
    print_board(current_board)

    start = time.time()

    move = move_function(current_board)

    end = time.time()

    current_board[move] = 'X'

    print(f"AI chooses position: {move}")
    print(f"Execution Time: {(end - start):.5f} seconds")

    print("\nBoard After Move:")
    print_board(current_board)

    if name == "MINIMAX":
        print(f"Nodes Visited: {minimax_nodes}")

    elif name == "ALPHA-BETA":
        print(f"Nodes Visited: {alpha_beta_nodes}")

    elif name == "HEURISTIC ALPHA-BETA":
        print(f"Nodes Visited: {heuristic_nodes}")


# -----------------------------------------
# MAIN PROGRAM
# -----------------------------------------

if __name__ == "__main__":

    # Sample board
    # X |   |
    #   | O |
    #   |   | X

    sample_board = [
        'X', ' ', ' ',
        ' ', 'O', ' ',
        ' ', ' ', 'X'
    ]

    run_algorithm(
        "MINIMAX",
        best_move_minimax,
        sample_board
    )

    run_algorithm(
        "ALPHA-BETA",
        best_move_alpha_beta,
        sample_board
    )

    run_algorithm(
        "HEURISTIC ALPHA-BETA",
        lambda b: best_move_heuristic(b, depth=4),
        sample_board
    )

    run_algorithm(
        "MONTE CARLO SEARCH",
        lambda b: best_move_mcts(b, simulations=500),
        sample_board
    )

    print("\nAll algorithms executed successfully.\n")