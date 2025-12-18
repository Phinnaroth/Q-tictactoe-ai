"""
Game Board Module for 5x5 Tic-Tac-Toe
Handles board state, move validation, and win detection
"""

import numpy as np
from typing import List, Tuple, Optional

class GameBoard:
    """
    Represents a 5x5 Tic-Tac-Toe board with win detection logic.

    Board representation:
    - 0: Empty cell
    - 1: Player 1 (X)
    - 2: Player 2 (O)
    """

    def __init__(self):
        """Initialize an empty 5x5 board."""
        self.size = 5
        self.board = np.zeros((self.size, self.size), dtype=int)
        self.move_history = []

    def reset(self):
        """Reset the board to initial empty state."""
        self.board = np.zeros((self.size, self.size), dtype=int)
        self.move_history = []

    def make_move(self, row: int, col: int, player: int) -> bool:
        """
        Place a move on the board.

        Args:
            row: Row index (0-4)
            col: Column index (0-4)
            player: Player number (1 or 2)

        Returns:
            True if move was valid and placed, False otherwise
        """
        if not self.is_valid_move(row, col):
            return False

        self.board[row, col] = player
        self.move_history.append((row, col, player))
        return True

    def is_valid_move(self, row: int, col: int) -> bool:
        """
        Check if a move is valid (cell is empty and within bounds).

        Args:
            row: Row index
            col: Column index

        Returns:
            True if the move is valid, False otherwise
        """
        if row < 0 or row >= self.size or col < 0 or col >= self.size:
            return False
        return self.board[row, col] == 0

    def get_empty_cells(self) -> List[Tuple[int, int]]:
        """
        Get all empty cells on the board.

        Returns:
            List of (row, col) tuples representing empty cells
        """
        empty_cells = []
        for row in range(self.size):
            for col in range(self.size):
                if self.board[row, col] == 0:
                    empty_cells.append((row, col))
        return empty_cells

    def check_winner(self) -> Optional[int]:
        """
        Check if there's a winner (4 in a row).

        Returns:
            Player number (1 or 2) if there's a winner, None otherwise
        """
        # Check horizontal lines
        for row in range(self.size):
            for col in range(self.size - 3):
                if self.board[row, col] != 0:
                    if all(self.board[row, col + i] == self.board[row, col] for i in range(4)):
                        return self.board[row, col]

        # Check vertical lines
        for row in range(self.size - 3):
            for col in range(self.size):
                if self.board[row, col] != 0:
                    if all(self.board[row + i, col] == self.board[row, col] for i in range(4)):
                        return self.board[row, col]

        # Check diagonal (top-left to bottom-right)
        for row in range(self.size - 3):
            for col in range(self.size - 3):
                if self.board[row, col] != 0:
                    if all(self.board[row + i, col + i] == self.board[row, col] for i in range(4)):
                        return self.board[row, col]

        # Check diagonal (top-right to bottom-left)
        for row in range(self.size - 3):
            for col in range(3, self.size):
                if self.board[row, col] != 0:
                    if all(self.board[row + i, col - i] == self.board[row, col] for i in range(4)):
                        return self.board[row, col]

        return None

    def is_full(self) -> bool:
        """
        Check if the board is full (draw condition).

        Returns:
            True if board is full, False otherwise
        """
        return len(self.get_empty_cells()) == 0

    def is_game_over(self) -> bool:
        """
        Check if the game is over (win or draw).

        Returns:
            True if game is over, False otherwise
        """
        return self.check_winner() is not None or self.is_full()

    def get_board_copy(self) -> np.ndarray:
        """
        Get a copy of the current board state.

        Returns:
            Copy of the board array
        """
        return self.board.copy()

    def set_board(self, board: np.ndarray):
        """
        Set the board to a specific state (used for simulation).

        Args:
            board: Board state to set
        """
        self.board = board.copy()

    def __str__(self) -> str:
        """String representation of the board."""
        symbols = {0: '.', 1: 'X', 2: 'O'}
        lines = []
        for row in self.board:
            lines.append(' '.join(symbols[cell] for cell in row))
        return '\n'.join(lines)
