"""
Quantum-Inspired AI Implementation for Tic-Tac-Toe
Uses simulated Grover's algorithm for the first move, then classical AI
"""

import numpy as np
import random
import math
from typing import Tuple, List, Optional
from game_board import GameBoard
from minimax_ai import MinimaxAI
from mcts_ai import MCTS_AI

class QuantumAI:
    """
    Hybrid Quantum-Inspired AI that uses quantum concepts for the first move.

    Quantum-Inspired First Move:
    1. Creates a superposition of two candidate moves
    2. Uses Grover's search algorithm (simulated classically) to amplify the best move
    3. Measures/collapses the superposition to select a single move

    After the first move, falls back to classical AI (Minimax or MCTS).

    Grover's Algorithm Simulation:
    Grover's algorithm provides quadratic speedup for searching unstructured databases.
    For N items, classical search requires O(N) queries, while Grover requires O(√N).

    We simulate this by:
    - Representing moves as quantum states with probability amplitudes
    - Applying Grover iterations to amplify good moves
    - Measuring (sampling) based on probability amplitudes
    """

    def __init__(self, player: int, classical_mode: str = 'minimax'):
        """
        Initialize Quantum-Inspired AI.

        Args:
            player: Player number (1 or 2)
            classical_mode: Classical AI to use after first move ('minimax' or 'mcts')
        """
        self.player = player
        self.opponent = 3 - player
        self.classical_mode = classical_mode
        self.first_move_made = False
        self.superposition_cells = None  # Track the two cells in superposition
        self.measured_cell = None  # Track which cell was measured

        # Initialize classical AI
        if classical_mode == 'minimax':
            self.classical_ai = MinimaxAI(player, max_depth=3)
        else:
            self.classical_ai = MCTS_AI(player, iterations=800)

    def reset(self):
        """Reset the AI for a new game."""
        self.first_move_made = False
        self.superposition_cells = None
        self.measured_cell = None

    def get_move(self, board: GameBoard) -> Tuple[int, int]:
        """
        Get the next move.

        First move uses quantum-inspired Grover's search.
        Subsequent moves use classical AI.

        Args:
            board: Current game board state

        Returns:
            (row, col) tuple representing the move
        """
        if not self.first_move_made:
            # Use quantum-inspired move for first move
            move = self._quantum_first_move(board)
            self.first_move_made = True
            return move
        else:
            # Use classical AI for subsequent moves
            return self.classical_ai.get_move(board)

    def _quantum_first_move(self, board: GameBoard) -> Tuple[int, int]:
        """
        Execute quantum-inspired first move using simulated Grover's algorithm.

        Process:
        1. Select candidate moves (2 cells for superposition)
        2. Evaluate each candidate using heuristics
        3. Apply Grover iterations to amplify the best move
        4. Measure (collapse) to select final move

        Args:
            board: Current game board state

        Returns:
            (row, col) tuple for the first move
        """
        empty_cells = board.get_empty_cells()

        # If board is empty, prefer center or near-center cells
        if len(empty_cells) == 25:
            # Center cell
            center = (2, 2)
            # Near-center cells with good strategic value
            strategic_cells = [(1, 1), (1, 3), (3, 1), (3, 3), (2, 1), (2, 3), (1, 2), (3, 2)]
            self.superposition_cells = [center, random.choice(strategic_cells)]
        else:
            # For non-empty boards, select two strategically valuable cells
            candidates = self._evaluate_candidates(board, empty_cells)
            # Take top 2 candidates for superposition
            self.superposition_cells = [candidates[0][0], candidates[1][0]]

        # Apply Grover's algorithm simulation
        best_move = self._grovers_search(board, self.superposition_cells)
        self.measured_cell = best_move

        return best_move

    def _evaluate_candidates(self, board: GameBoard, cells: List[Tuple[int, int]]) -> List[Tuple[Tuple[int, int], float]]:
        """
        Evaluate candidate cells for the quantum superposition.

        Uses heuristics to score each cell:
        - Center position bonus
        - Proximity to existing pieces
        - Potential winning lines

        Args:
            board: Current game board
            cells: List of empty cells to evaluate

        Returns:
            List of (cell, score) tuples sorted by score (descending)
        """
        scored_cells = []

        for cell in cells:
            score = self._evaluate_cell(board, cell)
            scored_cells.append((cell, score))

        # Sort by score (highest first)
        scored_cells.sort(key=lambda x: x[1], reverse=True)
        return scored_cells

    def _evaluate_cell(self, board: GameBoard, cell: Tuple[int, int]) -> float:
        """
        Evaluate a single cell position.

        Args:
            board: Game board
            cell: Cell to evaluate

        Returns:
            Score for the cell
        """
        row, col = cell
        score = 0.0

        # Center preference (cells closer to center are more valuable)
        center_dist = abs(row - 2) + abs(col - 2)
        score += (4 - center_dist) * 2

        # Check for potential winning lines
        # Simulate placing a piece and count open lines
        temp_board = GameBoard()
        temp_board.set_board(board.get_board_copy())
        temp_board.make_move(row, col, self.player)

        # Count potential lines (simplified evaluation)
        score += self._count_potential_lines(temp_board, row, col) * 5

        return score

    def _count_potential_lines(self, board: GameBoard, row: int, col: int) -> int:
        """
        Count potential winning lines through a position.

        Args:
            board: Game board
            row: Row position
            col: Column position

        Returns:
            Number of potential winning lines
        """
        count = 0
        directions = [
            (0, 1),   # Horizontal
            (1, 0),   # Vertical
            (1, 1),   # Diagonal \
            (1, -1)   # Diagonal /
        ]

        for dr, dc in directions:
            # Count how many pieces we have in this direction
            line_strength = 1  # The cell itself

            # Check forward direction
            for i in range(1, 4):
                r, c = row + dr * i, col + dc * i
                if 0 <= r < 5 and 0 <= c < 5:
                    if board.board[r, c] == self.player:
                        line_strength += 1
                    elif board.board[r, c] == self.opponent:
                        break
                else:
                    break

            # Check backward direction
            for i in range(1, 4):
                r, c = row - dr * i, col - dc * i
                if 0 <= r < 5 and 0 <= c < 5:
                    if board.board[r, c] == self.player:
                        line_strength += 1
                    elif board.board[r, c] == self.opponent:
                        break
                else:
                    break

            if line_strength >= 2:
                count += 1

        return count

    def _grovers_search(self, board: GameBoard, candidates: List[Tuple[int, int]]) -> Tuple[int, int]:
        """
        Simulate Grover's search algorithm to select the best move from candidates.

        Grover's Algorithm Overview:
        - Start with equal superposition: |ψ⟩ = (|0⟩ + |1⟩) / √2
        - Apply Grover iterations: G = (2|ψ⟩⟨ψ| - I) * Oracle
        - Oracle marks the "good" state (best move) with a phase flip
        - Each iteration amplifies the amplitude of the good state
        - After optimal iterations ≈ π√N/4, measure to get the good state

        Classical Simulation:
        We represent quantum states as probability amplitudes and simulate
        the amplitude amplification process.

        Args:
            board: Game board
            candidates: List of 2 candidate cells

        Returns:
            Selected cell after Grover iterations
        """
        # Evaluate both candidates
        scores = [self._evaluate_cell(board, cell) for cell in candidates]

        # Normalize scores to use as quality indicators
        total_score = sum(scores)
        if total_score == 0:
            # If equal, random choice
            return random.choice(candidates)

        qualities = [score / total_score for score in scores]

        # Initialize amplitudes (equal superposition)
        amplitudes = np.array([1.0 / np.sqrt(2), 1.0 / np.sqrt(2)])

        # Number of Grover iterations (approximately π√N/4 for N=2)
        # For 2 items, optimal is ~1 iteration
        num_iterations = 1

        for _ in range(num_iterations):
            # Oracle: Flip phase of the "good" state (higher quality)
            # The state with higher quality gets a negative phase
            oracle = np.array([1.0, 1.0])
            best_idx = 0 if qualities[0] > qualities[1] else 1
            oracle[best_idx] = -1.0
            amplitudes *= oracle

            # Diffusion operator: 2|ψ⟩⟨ψ| - I (inversion about average)
            average = np.mean(amplitudes)
            amplitudes = 2 * average - amplitudes

        # Measurement: Convert amplitudes to probabilities
        probabilities = np.abs(amplitudes) ** 2
        probabilities /= np.sum(probabilities)  # Normalize

        # Sample based on probabilities (measurement collapses superposition)
        choice_idx = np.random.choice(len(candidates), p=probabilities)

        return candidates[choice_idx]

    def get_quantum_info(self) -> dict:
        """
        Get information about the quantum first move.

        Returns:
            Dictionary with quantum move details
        """
        return {
            'superposition_cells': self.superposition_cells,
            'measured_cell': self.measured_cell,
            'first_move_made': self.first_move_made
        }
