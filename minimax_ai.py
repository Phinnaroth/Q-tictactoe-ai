"""
Minimax AI Implementation for Tic-Tac-Toe
Uses alpha-beta pruning for optimization
"""

import numpy as np
from typing import Tuple, Optional
from game_board import GameBoard

class MinimaxAI:
    """
    Classical AI using Minimax algorithm with alpha-beta pruning.

    Minimax is a deterministic decision-making algorithm that:
    1. Explores all possible game states
    2. Assumes opponent plays optimally
    3. Chooses moves that maximize the AI's minimum guaranteed score

    Alpha-beta pruning optimizes by eliminating branches that won't affect the final decision.
    """

    def __init__(self, player: int, max_depth: int = 3):
        """
        Initialize Minimax AI.

        Args:
            player: Player number (1 or 2)
            max_depth: Maximum search depth (limited for 5x5 board performance)
        """
        self.player = player
        self.opponent = 3 - player  # If player is 1, opponent is 2, and vice versa
        self.max_depth = max_depth
        self.nodes_explored = 0

    def get_move(self, board: GameBoard) -> Tuple[int, int]:
        """
        Get the best move using Minimax algorithm.

        Args:
            board: Current game board state

        Returns:
            (row, col) tuple representing the best move
        """
        self.nodes_explored = 0
        _, best_move = self.minimax(board, self.max_depth, float('-inf'), float('inf'), True)
        return best_move

    def minimax(self, board: GameBoard, depth: int, alpha: float, beta: float,
                is_maximizing: bool) -> Tuple[float, Optional[Tuple[int, int]]]:
        """
        Minimax algorithm with alpha-beta pruning.

        Args:
            board: Current board state
            depth: Remaining search depth
            alpha: Best score for maximizer (alpha pruning)
            beta: Best score for minimizer (beta pruning)
            is_maximizing: True if maximizing player's turn, False otherwise

        Returns:
            (score, move) tuple where score is the evaluation and move is the best move
        """
        self.nodes_explored += 1

        # Terminal conditions
        winner = board.check_winner()
        if winner == self.player:
            return 1000 + depth, None  # Prefer faster wins
        elif winner == self.opponent:
            return -1000 - depth, None  # Prefer slower losses
        elif board.is_full():
            return 0, None  # Draw
        elif depth == 0:
            return self.evaluate_board(board), None  # Depth limit reached

        empty_cells = board.get_empty_cells()
        best_move = None

        if is_maximizing:
            # Maximizing player (our AI)
            max_eval = float('-inf')

            for row, col in empty_cells:
                # Simulate move
                board.make_move(row, col, self.player)
                eval_score, _ = self.minimax(board, depth - 1, alpha, beta, False)
                board.board[row, col] = 0  # Undo move

                if eval_score > max_eval:
                    max_eval = eval_score
                    best_move = (row, col)

                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break  # Beta cutoff

            return max_eval, best_move
        else:
            # Minimizing player (opponent)
            min_eval = float('inf')

            for row, col in empty_cells:
                # Simulate move
                board.make_move(row, col, self.opponent)
                eval_score, _ = self.minimax(board, depth - 1, alpha, beta, True)
                board.board[row, col] = 0  # Undo move

                if eval_score < min_eval:
                    min_eval = eval_score
                    best_move = (row, col)

                beta = min(beta, eval_score)
                if beta <= alpha:
                    break  # Alpha cutoff

            return min_eval, best_move

    def evaluate_board(self, board: GameBoard) -> float:
        """
        Heuristic evaluation function for non-terminal board states.

        Evaluates the board by counting potential winning lines:
        - Lines with AI pieces and no opponent pieces are positive
        - Lines with opponent pieces and no AI pieces are negative

        Args:
            board: Board state to evaluate

        Returns:
            Evaluation score (positive favors AI, negative favors opponent)
        """
        score = 0

        # Evaluate all possible lines of 4
        # Horizontal lines
        for row in range(board.size):
            for col in range(board.size - 3):
                score += self._evaluate_line(board, [(row, col + i) for i in range(4)])

        # Vertical lines
        for row in range(board.size - 3):
            for col in range(board.size):
                score += self._evaluate_line(board, [(row + i, col) for i in range(4)])

        # Diagonal (top-left to bottom-right)
        for row in range(board.size - 3):
            for col in range(board.size - 3):
                score += self._evaluate_line(board, [(row + i, col + i) for i in range(4)])

        # Diagonal (top-right to bottom-left)
        for row in range(board.size - 3):
            for col in range(3, board.size):
                score += self._evaluate_line(board, [(row + i, col - i) for i in range(4)])

        return score

    def _evaluate_line(self, board: GameBoard, cells: list) -> float:
        """
        Evaluate a single line of 4 cells.

        Args:
            board: Game board
            cells: List of (row, col) tuples representing the line

        Returns:
            Score for this line
        """
        values = [board.board[row, col] for row, col in cells]
        ai_count = values.count(self.player)
        opp_count = values.count(self.opponent)

        # If both players have pieces in this line, it's blocked (score 0)
        if ai_count > 0 and opp_count > 0:
            return 0

        # Score based on number of pieces in line
        if ai_count > 0:
            return 10 ** ai_count  # Exponential scoring for more pieces
        elif opp_count > 0:
            return -(10 ** opp_count)
        else:
            return 0
