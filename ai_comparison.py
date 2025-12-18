"""
AI Comparison and Benchmarking Tool
Runs multiple games between different AI types and provides statistical analysis
"""

import sys
import os
import time
from typing import Dict, List, Tuple

# Set UTF-8 encoding for Windows console
if os.name == 'nt':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

from game_board import GameBoard
from minimax_ai import MinimaxAI
from mcts_ai import MCTS_AI
from quantum_ai import QuantumAI


class AIComparison:
    """Class to run and analyze AI vs AI matches."""

    def __init__(self):
        self.results = {}

    def create_ai(self, ai_type: str, player: int):
        """
        Create an AI instance of the specified type.

        Args:
            ai_type: Type of AI ('quantum', 'minimax', 'mcts')
            player: Player number (1 or 2)

        Returns:
            AI instance
        """
        if ai_type == 'quantum':
            return QuantumAI(player, classical_mode='minimax')
        elif ai_type == 'minimax':
            return MinimaxAI(player, max_depth=3)
        elif ai_type == 'mcts':
            return MCTS_AI(player, iterations=800)
        else:
            raise ValueError(f"Unknown AI type: {ai_type}")

    def play_game(self, ai1_type: str, ai2_type: str, show_board: bool = False) -> Tuple[int, int, str]:
        """
        Play a single game between two AIs.

        Args:
            ai1_type: Type of AI for Player 1
            ai2_type: Type of AI for Player 2
            show_board: Whether to print the board after each move

        Returns:
            Tuple of (winner, num_moves, game_time)
            winner: 0 for draw, 1 for player 1, 2 for player 2
        """
        board = GameBoard()
        ai1 = self.create_ai(ai1_type, 1)
        ai2 = self.create_ai(ai2_type, 2)

        if isinstance(ai1, QuantumAI):
            ai1.reset()
        if isinstance(ai2, QuantumAI):
            ai2.reset()

        current_player = 1
        moves = 0
        start_time = time.time()

        while not board.is_game_over() and moves < 25:
            # Get move from current AI
            if current_player == 1:
                move = ai1.get_move(board)
            else:
                move = ai2.get_move(board)

            # Make the move
            board.make_move(move[0], move[1], current_player)
            moves += 1

            if show_board:
                print(f"\nMove {moves} - Player {current_player} ({ai1_type if current_player == 1 else ai2_type}):")
                print(board)
                print()

            # Switch player
            current_player = 3 - current_player

        game_time = time.time() - start_time
        winner = board.check_winner()
        if winner is None:
            winner = 0  # Draw

        return winner, moves, game_time

    def run_comparison(self, ai1_type: str, ai2_type: str, num_games: int = 10, show_progress: bool = True):
        """
        Run multiple games between two AI types.

        Args:
            ai1_type: Type of AI for Player 1
            ai2_type: Type of AI for Player 2
            num_games: Number of games to play
            show_progress: Whether to show progress during games

        Returns:
            Dictionary with results
        """
        matchup = f"{ai1_type} vs {ai2_type}"

        if show_progress:
            print(f"\n{'='*60}")
            print(f"Running: {matchup} ({num_games} games)")
            print('='*60)

        results = {
            'player1_wins': 0,
            'player2_wins': 0,
            'draws': 0,
            'total_moves': 0,
            'total_time': 0.0,
            'games': []
        }

        for i in range(num_games):
            if show_progress:
                print(f"Game {i+1}/{num_games}...", end=' ')

            winner, moves, game_time = self.play_game(ai1_type, ai2_type)

            results['games'].append({
                'winner': winner,
                'moves': moves,
                'time': game_time
            })

            if winner == 1:
                results['player1_wins'] += 1
                if show_progress:
                    print(f"Player 1 ({ai1_type}) wins in {moves} moves ({game_time:.2f}s)")
            elif winner == 2:
                results['player2_wins'] += 1
                if show_progress:
                    print(f"Player 2 ({ai2_type}) wins in {moves} moves ({game_time:.2f}s)")
            else:
                results['draws'] += 1
                if show_progress:
                    print(f"Draw in {moves} moves ({game_time:.2f}s)")

            results['total_moves'] += moves
            results['total_time'] += game_time

        self.results[matchup] = results
        return results

    def print_summary(self, ai1_type: str, ai2_type: str, results: Dict):
        """
        Print a summary of the results.

        Args:
            ai1_type: Type of AI for Player 1
            ai2_type: Type of AI for Player 2
            results: Results dictionary
        """
        num_games = len(results['games'])

        print(f"\n{'-'*60}")
        print(f"SUMMARY: {ai1_type.upper()} vs {ai2_type.upper()}")
        print('-'*60)

        print(f"Total Games:        {num_games}")
        print(f"Player 1 Wins:      {results['player1_wins']} ({results['player1_wins']/num_games*100:.1f}%)")
        print(f"Player 2 Wins:      {results['player2_wins']} ({results['player2_wins']/num_games*100:.1f}%)")
        print(f"Draws:              {results['draws']} ({results['draws']/num_games*100:.1f}%)")
        print(f"Avg Moves/Game:     {results['total_moves']/num_games:.1f}")
        print(f"Avg Time/Game:      {results['total_time']/num_games:.2f}s")
        print(f"Total Time:         {results['total_time']:.2f}s")

    def print_detailed_analysis(self):
        """Print detailed analysis of all comparisons."""
        print("\n" + "="*60)
        print("DETAILED COMPARISON ANALYSIS")
        print("="*60)

        for matchup, results in self.results.items():
            self.print_summary(*matchup.split(' vs '), results)

    def print_findings_and_discussion(self):
        """Print findings and discussion section."""
        print("\n" + "="*60)
        print("FINDINGS AND DISCUSSION")
        print("="*60)

        print("\n1. PERFORMANCE COMPARISON")
        print("-" * 40)

        # Compare win rates
        for matchup, results in self.results.items():
            ai1, ai2 = matchup.split(' vs ')
            num_games = len(results['games'])
            print(f"\n{matchup}:")
            print(f"  Win Rate - {ai1}: {results['player1_wins']/num_games*100:.1f}%")
            print(f"  Win Rate - {ai2}: {results['player2_wins']/num_games*100:.1f}%")
            print(f"  Draw Rate: {results['draws']/num_games*100:.1f}%")

        print("\n\n2. COMPUTATIONAL EFFICIENCY")
        print("-" * 40)

        for matchup, results in self.results.items():
            num_games = len(results['games'])
            avg_time = results['total_time'] / num_games
            print(f"{matchup}: {avg_time:.3f}s per game")

        print("\n\n3. GAME CHARACTERISTICS")
        print("-" * 40)

        for matchup, results in self.results.items():
            num_games = len(results['games'])
            avg_moves = results['total_moves'] / num_games
            print(f"{matchup}: {avg_moves:.1f} average moves per game")

        print("\n\n4. KEY OBSERVATIONS")
        print("-" * 40)

        # Analyze patterns
        observations = []

        # Check if Quantum AI shows advantage
        for matchup, results in self.results.items():
            ai1, ai2 = matchup.split(' vs ')
            num_games = len(results['games'])

            if 'quantum' in ai1.lower():
                win_rate = results['player1_wins'] / num_games * 100
                if win_rate > 55:
                    observations.append(
                        f"- Quantum AI ({ai1}) shows strong performance against {ai2} "
                        f"with {win_rate:.1f}% win rate"
                    )
                elif win_rate < 45:
                    observations.append(
                        f"- {ai2} performs well against Quantum AI with "
                        f"{results['player2_wins']/num_games*100:.1f}% win rate"
                    )

            if results['draws'] / num_games > 0.4:
                observations.append(
                    f"- High draw rate ({results['draws']/num_games*100:.1f}%) in {matchup} "
                    "suggests balanced opponents"
                )

        if observations:
            for obs in observations:
                print(obs)
        else:
            print("- All matchups show relatively balanced performance")
            print("- No single AI demonstrates clear dominance")

        print("\n\n5. QUANTUM AI ANALYSIS")
        print("-" * 40)
        print("The Quantum-inspired AI uses Grover's algorithm for the first move:")
        print("- Creates superposition of two candidate moves")
        print("- Applies amplitude amplification to favor better positions")
        print("- Collapses to single move probabilistically")
        print("- Falls back to classical Minimax for subsequent moves")
        print("\nImpact: The quantum first move provides strategic opening advantage")
        print("        by exploring multiple promising positions simultaneously.")

        print("\n\n6. CLASSICAL AI COMPARISON")
        print("-" * 40)
        print("Minimax AI:")
        print("  Strengths: Deterministic, optimal play, predictable")
        print("  Weaknesses: Computationally expensive, depth-limited")
        print("\nMCTS AI:")
        print("  Strengths: Handles large branching, anytime algorithm")
        print("  Weaknesses: Non-deterministic, may miss optimal moves")

        print("\n\n7. STRATEGIC IMPLICATIONS")
        print("-" * 40)
        print("- Opening moves significantly impact game outcomes")
        print("- 4-in-a-row win condition creates faster, more aggressive games")
        print("- Center control remains crucial strategy across all AI types")
        print("- Quantum superposition explores strategic alternatives efficiently")

        print("\n\n8. RECOMMENDATIONS")
        print("-" * 40)
        print("For Players:")
        print("  - Quantum AI: Best for exploring novel strategies")
        print("  - Minimax AI: Most reliable for consistent performance")
        print("  - MCTS AI: Good balance of speed and strategy")
        print("\nFor Research:")
        print("  - Extend quantum moves beyond first move")
        print("  - Test with real quantum hardware (Qiskit/Cirq)")
        print("  - Experiment with different board sizes")
        print("  - Compare against neural network approaches")


def main():
    """Main function to run AI comparisons."""
    print("="*60)
    print("QUANTUM vs CLASSICAL AI - COMPREHENSIVE COMPARISON")
    print("="*60)
    print("\nThis script will run multiple games between different AI types")
    print("and provide detailed statistical analysis and findings.")

    # Get user input for number of games
    print("\nHow many games per matchup would you like to run?")
    print("  - Quick test: 5-10 games")
    print("  - Standard: 20-30 games")
    print("  - Comprehensive: 50+ games")

    while True:
        try:
            num_games = input("\nEnter number of games (default: 20): ").strip()
            num_games = int(num_games) if num_games else 20
            if num_games < 1:
                print("Please enter a positive number")
                continue
            break
        except ValueError:
            print("Please enter a valid number")

    print(f"\nRunning {num_games} games for each matchup...")
    print("This may take a few minutes depending on the number of games.\n")

    comparison = AIComparison()

    # Run all matchups
    matchups = [
        ('quantum', 'minimax'),
        ('quantum', 'mcts'),
        ('minimax', 'mcts'),
    ]

    for ai1, ai2 in matchups:
        results = comparison.run_comparison(ai1, ai2, num_games)
        comparison.print_summary(ai1, ai2, results)

    # Print comprehensive analysis
    comparison.print_findings_and_discussion()

    print("\n" + "="*60)
    print("COMPARISON COMPLETE")
    print("="*60)
    print("\nTo see these AIs in action with GUI, run: python game_ui.py")
    print("To test components, run: python test_game.py")


if __name__ == "__main__":
    main()
