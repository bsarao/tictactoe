"""
Tic Tac Toe Player
"""

import math

# Constants for player symbols and empty cells
X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    # Count X's and O's on the board
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)
    
    # X goes first, so if there are equal numbers of X and O,
    # it's X's turn; otherwise it's O's turn
    return X if x_count == o_count else O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    # A valid action is any empty cell on the board
    return {(i, j) for i in range(3) for j in range(3) if board[i][j] == EMPTY}


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    # Unpack the action coordinates
    i, j = action
    
    # Validate the action
    if board[i][j] != EMPTY:
        raise ValueError("Invalid action: cell is already occupied")
        
    # Create a deep copy of the board
    new_board = [row.copy() for row in board]
    
    # Place the current player's mark in the selected cell
    new_board[i][j] = player(board)
    
    return new_board


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # Define winning patterns to check
    win_patterns = [
        # Check rows
        lambda b, p: any(row.count(p) == 3 for row in b),
        
        # Check columns
        lambda b, p: any(all(b[row][col] == p for row in range(3)) for col in range(3)),
        
        # Check diagonal from top-left to bottom-right
        lambda b, p: all(b[i][i] == p for i in range(3)),
        
        # Check diagonal from top-right to bottom-left
        lambda b, p: all(b[i][2-i] == p for i in range(3))
    ]
    
    # Check if X has won
    if any(pattern(board, X) for pattern in win_patterns):
        return X
        
    # Check if O has won
    if any(pattern(board, O) for pattern in win_patterns):
        return O
        
    # No winner yet
    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    # Game is over if there's a winner
    if winner(board) is not None:
        return True
    
    # Game is over if all cells are filled
    if all(cell is not EMPTY for row in board for cell in row):
        return True
        
    # Game is still ongoing
    return False


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    result = winner(board)
    if result == X:
        return 1
    if result == O:
        return -1
    return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    # Base case: if the game is over, no action is possible
    if terminal(board):
        return None
    
    # Determine which player's turn it is
    current_player = player(board)
    
    # Helper function for maximizing player (X)
    def max_value(board):
        """Returns the utility value and best action for maximizing player."""
        # Base case: if the game is over, return the utility value
        if terminal(board):
            return utility(board), None
            
        # Initialize with worst possible value and no action
        v = -math.inf
        best_action = None
        
        # Try all possible actions and choose the best one
        for action in actions(board):
            # Get the value resulting from the opponent's best play
            min_v, _ = min_value(result(board, action))
            
            # Update if this action leads to a better outcome
            if min_v > v:
                v = min_v
                best_action = action
                
        return v, best_action
    
    # Helper function for minimizing player (O)
    def min_value(board):
        """Returns the utility value and best action for minimizing player."""
        # Base case: if the game is over, return the utility value
        if terminal(board):
            return utility(board), None
            
        # Initialize with worst possible value and no action
        v = math.inf
        best_action = None
        
        # Try all possible actions and choose the best one
        for action in actions(board):
            # Get the value resulting from the opponent's best play
            max_v, _ = max_value(result(board, action))
            
            # Update if this action leads to a better outcome
            if max_v < v:
                v = max_v
                best_action = action
                
        return v, best_action
    
    # Return the optimal action based on the current player
    if current_player == X:
        _, action = max_value(board)
    else:
        _, action = min_value(board)
    
    return action
