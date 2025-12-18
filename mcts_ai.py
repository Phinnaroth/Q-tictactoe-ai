"""
Monte Carlo Tree Search (MCTS) AI Implementation for Tic-Tac-Toe
Uses random simulations to evaluate moves probabilistically
"""

import numpy as np
import random
import math
from typing import Tuple, Optional
from game_board import GameBoard

class MCTSNode:
    """
    Node in the Monte Carlo Tree Search tree.

    Each node represents a game state and tracks:
    - Visit count: Number of times this node was visited
    - Win count: Number of simulations that resulted in wins
    - Children: Possible next states
    """

    def __init__(self, board: GameBoard, parent=None, move: Optional[Tuple[int, int]] = None, player: int = 1):
        """
        Initialize an MCTS node.

        Args:
            board: Game board state at this node
            parent: Parent node (None for root)
            move: Move that led to this state
            player: Current player at this node
        """
        self.board = board.get_board_copy()
        self.parent = parent
        self.move = move
        self.player = player
        self.children = []
        self.visits = 0
        self.wins = 0
        self.untried_moves = board.get_empty_cells()

    def is_fully_expanded(self) -> bool:
        """Check if all possible moves from this node have been tried."""
        return len(self.untried_moves) == 0

    def best_child(self, exploration_weight: float = 1.41) -> 'MCTSNode':
        """
        Select the best child node using UCB1 formula.

        UCB1 (Upper Confidence Bound) balances:
        - Exploitation: Selecting nodes with high win rates
        - Exploration: Selecting nodes that haven't been visited much

        Formula: wins/visits + exploration_weight * sqrt(ln(parent_visits) / visits)

        Args:
            exploration_weight: Weight for exploration term (default sqrt(2))

        Returns:
            Child node with highest UCB1 score
        """
        return max(self.children, key=lambda child:
                   child.wins / child.visits +
                   exploration_weight * math.sqrt(math.log(self.visits) / child.visits))

    def expand(self) -> 'MCTSNode':
        """
        Expand the tree by trying an untried move.

        Returns:
            New child node representing the expanded state
        """
        move = self.untried_moves.pop()
        new_board = GameBoard()
        new_board.set_board(self.board)
        new_board.make_move(move[0], move[1], self.player)

        child = MCTSNode(new_board, parent=self, move=move, player=3 - self.player)
        self.children.append(child)
        return child


class MCTS_AI:
    """
    Monte Carlo Tree Search AI.

    MCTS is a probabilistic search algorithm that:
    1. Selection: Navigate tree using UCB1 to select promising nodes
    2. Expansion: Add a new child node to the tree
    3. Simulation: Play out a random game from the new node
    4. Backpropagation: Update statistics for all nodes in the path

    Unlike Minimax, MCTS doesn't require perfect evaluation and can handle
    large branching factors by focusing on promising moves.
    """

    def __init__(self, player: int, iterations: int = 1000):
        """
        Initialize MCTS AI.

        Args:
            player: Player number (1 or 2)
            iterations: Number of MCTS iterations per move
        """
        self.player = player
        self.opponent = 3 - player
        self.iterations = iterations
        self.simulations_run = 0

    def get_move(self, board: GameBoard) -> Tuple[int, int]:
        """
        Get the best move using MCTS.

        Args:
            board: Current game board state

        Returns:
            (row, col) tuple representing the best move
        """
        self.simulations_run = 0
        root = MCTSNode(board, player=self.player)

        # Run MCTS iterations
        for _ in range(self.iterations):
            node = root

            # Selection: Traverse tree to find a node to expand
            while node.is_fully_expanded() and len(node.children) > 0:
                node = node.best_child()

            # Check if game is over at this node
            temp_board = GameBoard()
            temp_board.set_board(node.board)

            if not temp_board.is_game_over():
                # Expansion: Add a new child node
                if not node.is_fully_expanded():
                    node = node.expand()

                # Simulation: Play out a random game
                winner = self._simulate(temp_board, node.player)
                self.simulations_run += 1
            else:
                winner = temp_board.check_winner()

            # Backpropagation: Update node statistics
            while node is not None:
                node.visits += 1
                if winner == self.player:
                    node.wins += 1
                elif winner is None:  # Draw
                    node.wins += 0.5
                node = node.parent

        # Select move with highest visit count (most explored)
        best_child = max(root.children, key=lambda child: child.visits)
        return best_child.move

    def _simulate(self, board: GameBoard, current_player: int) -> Optional[int]:
        """
        Simulate a random game from the current board state.

        Args:
            board: Starting board state
            current_player: Player to start simulation

        Returns:
            Winner (player number) or None for draw
        """
        sim_board = GameBoard()
        sim_board.set_board(board.get_board_copy())
        player = current_player

        while not sim_board.is_game_over():
            empty_cells = sim_board.get_empty_cells()
            if not empty_cells:
                break

            # Random move selection for simulation
            move = random.choice(empty_cells)
            sim_board.make_move(move[0], move[1], player)
            player = 3 - player

        return sim_board.check_winner()

    def get_statistics(self) -> dict:
        """
        Get statistics about the last move decision.

        Returns:
            Dictionary with statistics
        """
        return {
            'simulations': self.simulations_run,
            'iterations': self.iterations
        }
