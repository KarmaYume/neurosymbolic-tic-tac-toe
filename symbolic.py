from neural import evaluate_moves


WIN_PATTERNS = [
        [0,1,2],[0,3,6],[0,4,8],[1,4,7], [2,4,6], [3,5,8],[3,4,5], [6,7,8]
        ]

def legal_moves(board):
    return [i for i, v in enumerate(board) if v == ""]

def check_win(board, player):
    for pattern in WIN_PATTERNS:
        if all(board[i] == player for i in pattern):
            return True
    return False

def check_draw(board):
    return "" not in board 

def evaluate_game(board):

    print("Evaluating Board:", board)

    if check_win(board, "X"):
        print("X wins")
        return "x wins"
    if check_win (board, "O"):
        print("O wins")
        return "O wins"
    if check_draw(board):
        print("Game draw")
        return "Draw"

    return "ongoing"

def neurosymbolic_move(board):
    state = evaluate_game(board)

    if state != "ongoing":
        return -1, f"Game Over: {state}"

    moves = legal_moves(board)

    for m in moves:
        copy = board.copy()
        copy[m] = "O"
        if check_win(copy, "O"):
            return m,"symbolic: winning move"

    for m in moves:
        copy = board.copy()
        copy[m] = "X"
        if check_win(copy, "X"):
            return m, "Symbolic: Bocking opponent win"

    scores = evaluate_moves(board)

    best_move = max(moves, key = lambda m: scores[m].item())

    return best_move, "Neural: Best Evaluated Move"


