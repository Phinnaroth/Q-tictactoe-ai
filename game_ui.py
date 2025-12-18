"""
Graphical User Interface for Quantum Tic-Tac-Toe
Built with Tkinter - Enhanced with Gameplay Visualization and AI Comparison
"""

import tkinter as tk
from tkinter import messagebox, ttk
import threading
import time
from typing import Optional, Tuple, Dict, List

from game_board import GameBoard
from minimax_ai import MinimaxAI
from mcts_ai import MCTS_AI
from quantum_ai import QuantumAI

class TicTacToeUI:
    """
    Main UI class for the Quantum Tic-Tac-Toe game.

    Features:
    - Interactive 5x5 game board
    - Player vs AI or AI vs AI modes
    - AI type selection (Minimax, MCTS, Quantum)
    - Move visualization with quantum superposition highlighting
    - Game statistics and result tracking
    """

    def __init__(self, root):
        """
        Initialize the game UI.

        Args:
            root: Tkinter root window
        """
        self.root = root
        self.root.title("Quantum vs Classical AI Tic-Tac-Toe - Gameplay & Comparison")
        self.root.geometry("1400x800")
        self.root.resizable(False, False)

        # Game state
        self.board = GameBoard()
        self.current_player = 1
        self.game_mode = "ai_vs_ai"  # Changed default to ai_vs_ai for demo
        self.player1_ai = None
        self.player2_ai = None
        self.game_active = False
        self.ai_thinking = False
        self.move_count = 0
        self.move_delay = 1000
        self.auto_play = False

        # Statistics for current session
        self.stats = {
            'player1_wins': 0,
            'player2_wins': 0,
            'draws': 0,
            'games_played': 0
        }

        # Comparison mode statistics
        self.comparison_stats = {}
        self.comparison_running = False

        # Move history
        self.move_history = []

        # UI components
        self.buttons = []
        self.info_label = None
        self.stats_text = None
        self.quick_result_text = None
        self.comparison_text = None

        # Create UI with tabs
        self._create_ui()

    def _create_ui(self):
        """Create all UI components with tabs."""
        # Title
        title_label = tk.Label(self.root, text="Quantum vs Classical AI Tic-Tac-Toe - Gameplay & Comparison",
                               font=("Arial", 18, "bold"), bg="#2c3e50", fg="white", pady=12)
        title_label.pack(fill=tk.X)

        # Create notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Tab 1: Gameplay with Visualization
        gameplay_tab = tk.Frame(self.notebook, bg="#ecf0f1")
        self.notebook.add(gameplay_tab, text="  Live Gameplay  ")
        self._create_gameplay_tab(gameplay_tab)

        # Tab 2: AI Comparison
        comparison_tab = tk.Frame(self.notebook, bg="#ecf0f1")
        self.notebook.add(comparison_tab, text="  AI Comparison  ")
        self._create_comparison_tab(comparison_tab)

    def _create_gameplay_tab(self, parent):
        """Create the gameplay tab with visualization."""
        # Main container
        main_frame = tk.Frame(parent, bg="#ecf0f1")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Left side: Game board
        board_frame = tk.Frame(main_frame, bg="#ecf0f1")
        board_frame.pack(side=tk.LEFT, padx=10, pady=10)

        self._create_board(board_frame)

        # Right side: Controls, info, and move log
        right_frame = tk.Frame(main_frame, bg="#ecf0f1", width=600)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        self._create_controls(right_frame)
        self._create_gameplay_info_panel(right_frame)

    def _create_board(self, parent):
        """
        Create the 5x5 game board.

        Args:
            parent: Parent frame
        """
        board_container = tk.Frame(parent, bg="#34495e", bd=5, relief=tk.RAISED)
        board_container.pack()

        self.buttons = []
        for row in range(5):
            button_row = []
            for col in range(5):
                btn = tk.Button(board_container, text="", font=("Arial", 24, "bold"),
                               width=4, height=2, bg="#ecf0f1",
                               command=lambda r=row, c=col: self._on_cell_click(r, c))
                btn.grid(row=row, column=col, padx=2, pady=2)
                button_row.append(btn)
            self.buttons.append(button_row)

    def _create_controls(self, parent):
        """
        Create game control panel.

        Args:
            parent: Parent frame
        """
        control_panel = tk.LabelFrame(parent, text="Game Controls", font=("Arial", 12, "bold"),
                                      bg="#ecf0f1", fg="#2c3e50", padx=10, pady=10)
        control_panel.pack(fill=tk.X, pady=5)

        # Game mode selection
        tk.Label(control_panel, text="Game Mode:", font=("Arial", 10, "bold"),
                bg="#ecf0f1").pack(anchor=tk.W, pady=(0, 5))

        mode_frame = tk.Frame(control_panel, bg="#ecf0f1")
        mode_frame.pack(fill=tk.X, pady=(0, 10))

        self.mode_var = tk.StringVar(value="human_vs_ai")
        tk.Radiobutton(mode_frame, text="Human vs AI", variable=self.mode_var,
                      value="human_vs_ai", bg="#ecf0f1", font=("Arial", 9),
                      command=self._on_mode_change).pack(anchor=tk.W)
        tk.Radiobutton(mode_frame, text="AI vs AI", variable=self.mode_var,
                      value="ai_vs_ai", bg="#ecf0f1", font=("Arial", 9),
                      command=self._on_mode_change).pack(anchor=tk.W)

        # AI Selection
        tk.Label(control_panel, text="Player 1 (X) AI:", font=("Arial", 10, "bold"),
                bg="#ecf0f1").pack(anchor=tk.W, pady=(5, 5))

        self.player1_ai_var = tk.StringVar(value="quantum")
        ai_types = [("Quantum AI", "quantum"), ("Minimax", "minimax"), ("MCTS", "mcts")]

        for text, value in ai_types:
            tk.Radiobutton(control_panel, text=text, variable=self.player1_ai_var,
                          value=value, bg="#ecf0f1", font=("Arial", 9)).pack(anchor=tk.W)

        tk.Label(control_panel, text="Player 2 (O) AI:", font=("Arial", 10, "bold"),
                bg="#ecf0f1").pack(anchor=tk.W, pady=(10, 5))

        self.player2_ai_var = tk.StringVar(value="minimax")

        for text, value in ai_types:
            tk.Radiobutton(control_panel, text=text, variable=self.player2_ai_var,
                          value=value, bg="#ecf0f1", font=("Arial", 9)).pack(anchor=tk.W)

        # Buttons
        btn_frame = tk.Frame(control_panel, bg="#ecf0f1")
        btn_frame.pack(fill=tk.X, pady=(10, 0))

        self.start_btn = tk.Button(btn_frame, text="Start New Game", font=("Arial", 11, "bold"),
                                   bg="#27ae60", fg="white", command=self._start_game,
                                   cursor="hand2", relief=tk.RAISED, bd=3)
        self.start_btn.pack(fill=tk.X, pady=2)

        self.reset_stats_btn = tk.Button(btn_frame, text="Reset Statistics",
                                         font=("Arial", 10), bg="#e74c3c", fg="white",
                                         command=self._reset_statistics, cursor="hand2",
                                         relief=tk.RAISED, bd=3)
        self.reset_stats_btn.pack(fill=tk.X, pady=2)

    def _create_gameplay_info_panel(self, parent):
        """Create information panel showing game status and statistics."""
        # Current game info
        info_frame = tk.LabelFrame(parent, text="Game Information", font=("Arial", 12, "bold"),
                                   bg="#ecf0f1", fg="#2c3e50", padx=10, pady=10)
        info_frame.pack(fill=tk.X, pady=(0, 10))

        self.info_label = tk.Label(info_frame, text="Click 'Start New Game' to begin",
                                   font=("Arial", 10), bg="#ecf0f1", fg="#2c3e50",
                                   wraplength=500, justify=tk.LEFT)
        self.info_label.pack(anchor=tk.W, pady=5)

        # Session Statistics
        stats_frame = tk.LabelFrame(parent, text="Session Statistics", font=("Arial", 12, "bold"),
                                    bg="#ecf0f1", fg="#2c3e50", padx=10, pady=10)
        stats_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        self.stats_text = tk.Text(stats_frame, height=10, font=("Courier", 10),
                                  bg="white", fg="#2c3e50", relief=tk.SUNKEN, bd=2,
                                  state=tk.NORMAL)
        self.stats_text.pack(fill=tk.BOTH, expand=True)
        self._update_stats_display()

        # Quick Comparison Panel
        quick_compare_frame = tk.LabelFrame(parent, text="Quick Comparison",
                                           font=("Arial", 12, "bold"),
                                           bg="#ecf0f1", fg="#2c3e50", padx=10, pady=10)
        quick_compare_frame.pack(fill=tk.BOTH, expand=True)

        tk.Label(quick_compare_frame, text="Run 10 games with current AI selection:",
                font=("Arial", 9), bg="#ecf0f1").pack(anchor=tk.W, pady=(0, 5))

        self.quick_compare_btn = tk.Button(quick_compare_frame, text="Quick Compare (10 Games)",
                                          font=("Arial", 10, "bold"), bg="#3498db", fg="white",
                                          command=self._run_quick_comparison, cursor="hand2",
                                          relief=tk.RAISED, bd=3)
        self.quick_compare_btn.pack(fill=tk.X, pady=5)

        self.quick_result_text = tk.Text(quick_compare_frame, height=8, font=("Courier", 9),
                                        bg="white", fg="#2c3e50", relief=tk.SUNKEN, bd=2,
                                        state=tk.DISABLED, wrap=tk.WORD)
        self.quick_result_text.pack(fill=tk.BOTH, expand=True, pady=(5, 0))

    def _create_comparison_tab(self, parent):
        """Create the AI comparison tab."""
        main_frame = tk.Frame(parent, bg="#ecf0f1")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Control panel
        control_panel = tk.LabelFrame(main_frame, text="Comparison Settings",
                                     font=("Arial", 12, "bold"), bg="#ecf0f1",
                                     fg="#2c3e50", padx=15, pady=15)
        control_panel.pack(fill=tk.X, pady=(0, 10))

        # Number of games
        tk.Label(control_panel, text="Games per matchup:", font=("Arial", 10, "bold"),
                bg="#ecf0f1").grid(row=0, column=0, sticky=tk.W, pady=5, padx=5)

        self.num_comparison_games = tk.IntVar(value=10)
        games_spinbox = tk.Spinbox(control_panel, from_=5, to=100, increment=5,
                                   textvariable=self.num_comparison_games, width=10)
        games_spinbox.grid(row=0, column=1, pady=5, padx=5)

        # Matchup selection
        tk.Label(control_panel, text="Select Matchups:", font=("Arial", 10, "bold"),
                bg="#ecf0f1").grid(row=1, column=0, sticky=tk.W, pady=5, padx=5, columnspan=2)

        self.matchup_vars = {}
        matchups = [
            ("Classical (Minimax) vs Classical (Minimax)", "minimax_vs_minimax"),
            ("Classical (Minimax) vs Classical (MCTS)", "minimax_vs_mcts"),
            ("Classical (Minimax) vs Quantum Hybrid", "minimax_vs_quantum"),
            ("Classical (MCTS) vs Quantum Hybrid", "mcts_vs_quantum"),
            ("Quantum Hybrid vs Quantum Hybrid", "quantum_vs_quantum")
        ]

        for i, (label, key) in enumerate(matchups):
            var = tk.BooleanVar(value=True)
            self.matchup_vars[key] = var
            tk.Checkbutton(control_panel, text=label, variable=var, bg="#ecf0f1",
                          font=("Arial", 9)).grid(row=i+2, column=0, columnspan=2,
                                                 sticky=tk.W, padx=20)

        # Run button
        btn_frame = tk.Frame(control_panel, bg="#ecf0f1")
        btn_frame.grid(row=len(matchups)+2, column=0, columnspan=2, pady=10)

        self.run_comparison_btn = tk.Button(btn_frame, text="RUN COMPARISON",
                                           font=("Arial", 11, "bold"), bg="#27ae60",
                                           fg="white", command=self._run_comparison,
                                           width=20, height=2, cursor="hand2",
                                           relief=tk.RAISED, bd=3)
        self.run_comparison_btn.pack()

        # Results panel
        results_frame = tk.LabelFrame(main_frame, text="Comparison Results",
                                     font=("Arial", 12, "bold"), bg="#ecf0f1",
                                     fg="#2c3e50", padx=10, pady=10)
        results_frame.pack(fill=tk.BOTH, expand=True)

        result_scrollbar = tk.Scrollbar(results_frame)
        result_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.comparison_text = tk.Text(results_frame, font=("Courier", 9),
                                      bg="white", fg="#2c3e50", wrap=tk.WORD,
                                      yscrollcommand=result_scrollbar.set,
                                      state=tk.DISABLED)
        self.comparison_text.pack(fill=tk.BOTH, expand=True)
        result_scrollbar.config(command=self.comparison_text.yview)

        # Configure tags
        self.comparison_text.tag_config("header", font=("Courier", 10, "bold"), foreground="#2c3e50")
        self.comparison_text.tag_config("winner", font=("Courier", 9, "bold"), foreground="#27ae60")
        self.comparison_text.tag_config("matchup", font=("Courier", 9, "bold"), foreground="#3498db")

    def _on_mode_change(self):
        """Handle game mode change."""
        self.game_mode = self.mode_var.get()

    def _start_game(self):
        """Start a new game."""
        # Reset board
        self.board.reset()
        self.current_player = 1
        self.game_active = True
        self.move_count = 0
        self.move_history = []
        self._update_board_display()

        # Clear quick comparison results
        if self.quick_result_text:
            self.quick_result_text.config(state=tk.NORMAL)
            self.quick_result_text.delete(1.0, tk.END)
            self.quick_result_text.config(state=tk.DISABLED)

        # Initialize AIs
        player1_type = self.player1_ai_var.get()
        player2_type = self.player2_ai_var.get()

        # Player 1 AI
        if player1_type == "quantum":
            self.player1_ai = QuantumAI(1, classical_mode='minimax')
        elif player1_type == "minimax":
            self.player1_ai = MinimaxAI(1, max_depth=3)
        else:  # mcts
            self.player1_ai = MCTS_AI(1, iterations=800)

        # Player 2 AI
        if player2_type == "quantum":
            self.player2_ai = QuantumAI(2, classical_mode='minimax')
        elif player2_type == "minimax":
            self.player2_ai = MinimaxAI(2, max_depth=3)
        else:  # mcts
            self.player2_ai = MCTS_AI(2, iterations=800)

        # Reset quantum AI if used
        if isinstance(self.player1_ai, QuantumAI):
            self.player1_ai.reset()
        if isinstance(self.player2_ai, QuantumAI):
            self.player2_ai.reset()

        self._update_info(f"Game started! {self._get_player_name(1)} to move.")

        # If AI vs AI or if AI goes first, make AI move
        if self.game_mode == "ai_vs_ai" or self.current_player == 1:
            self.root.after(500, self._ai_move)

    def _on_cell_click(self, row: int, col: int):
        """
        Handle cell click by human player.

        Args:
            row: Row index
            col: Column index
        """
        if not self.game_active or self.ai_thinking:
            return

        if self.game_mode == "ai_vs_ai":
            return  # No human interaction in AI vs AI mode

        if self.current_player == 2:  # Human is player 2
            if self.board.make_move(row, col, self.current_player):
                self._update_board_display()
                self._check_game_over()

                if self.game_active:
                    self.current_player = 1
                    self.root.after(500, self._ai_move)

    def _ai_move(self):
        """Execute AI move in a separate thread to keep UI responsive."""
        if not self.game_active or self.ai_thinking:
            return

        self.ai_thinking = True

        # Get current AI
        current_ai = self.player1_ai if self.current_player == 1 else self.player2_ai
        ai_name = self._get_ai_name(current_ai)

        self._update_info(f"Player {self.current_player} ({ai_name}) is thinking...")

        # Run AI in thread
        thread = threading.Thread(target=self._execute_ai_move, args=(current_ai,))
        thread.daemon = True
        thread.start()

    def _execute_ai_move(self, ai):
        """
        Execute AI move in background thread.

        Args:
            ai: AI instance to get move from
        """
        # Get move from AI
        move = ai.get_move(self.board)

        # Schedule UI update in main thread
        self.root.after(0, self._complete_ai_move, move, ai)

    def _complete_ai_move(self, move: Tuple[int, int], ai):
        """
        Complete AI move and update UI.

        Args:
            move: (row, col) tuple
            ai: AI instance that made the move
        """
        row, col = move
        self.move_count += 1

        # Make the move
        if self.board.make_move(row, col, self.current_player):
            self._update_board_display()

            # Record move
            ai_name = self._get_ai_name(ai)
            self.move_history.append({
                'player': self.current_player,
                'move': move,
                'ai': ai_name
            })

            # Check for quantum move highlighting
            if isinstance(ai, QuantumAI):
                quantum_info = ai.get_quantum_info()
                if quantum_info['superposition_cells'] and quantum_info['measured_cell']:
                    self._highlight_quantum_move(quantum_info)

            self._check_game_over()

            if self.game_active:
                self.current_player = 3 - self.current_player
                self.ai_thinking = False

                if self.game_mode == "ai_vs_ai":
                    self.root.after(self.move_delay, self._ai_move)
                elif self.current_player == 1:
                    self.root.after(500, self._ai_move)
                else:
                    self._update_info("Your turn (Player 2 - O)")
            else:
                self.ai_thinking = False
        else:
            self.ai_thinking = False

    def _highlight_quantum_move(self, quantum_info: dict):
        """
        Highlight the quantum superposition and measured cell.

        Args:
            quantum_info: Dictionary with quantum move information
        """
        superposition = quantum_info['superposition_cells']
        measured = quantum_info['measured_cell']

        if not superposition or not measured:
            return

        # Highlight superposition cells temporarily
        for cell in superposition:
            row, col = cell
            if cell != measured:
                self.buttons[row][col].config(bg="#f39c12")  # Orange for superposition

        # Update info
        self._update_info(
            f"Quantum Move: Superposition collapsed!\n"
            f"Candidates: {superposition}\n"
            f"Measured: {measured}"
        )

        # Reset highlighting after delay
        self.root.after(2000, self._reset_cell_colors)

    def _reset_cell_colors(self):
        """Reset cell background colors."""
        for row in range(5):
            for col in range(5):
                if self.board.board[row, col] == 0:
                    self.buttons[row][col].config(bg="#ecf0f1")

    def _update_board_display(self):
        """Update the visual display of the board."""
        symbols = {0: "", 1: "X", 2: "O"}
        colors = {0: "#ecf0f1", 1: "#3498db", 2: "#e74c3c"}

        for row in range(5):
            for col in range(5):
                value = self.board.board[row, col]
                self.buttons[row][col].config(text=symbols[value], fg=colors[value])

    def _check_game_over(self):
        """Check if game is over and handle end game."""
        winner = self.board.check_winner()

        if winner:
            self.game_active = False
            winner_name = self._get_player_name(winner)
            self._update_info(f"Game Over! {winner_name} wins!")

            if winner == 1:
                self.stats['player1_wins'] += 1
            else:
                self.stats['player2_wins'] += 1
            self.stats['games_played'] += 1

            self._update_stats_display()
            self._highlight_winner()

        elif self.board.is_full():
            self.game_active = False
            self._update_info("Game Over! It's a draw!")
            self.stats['draws'] += 1
            self.stats['games_played'] += 1
            self._update_stats_display()

    def _highlight_winner(self):
        """Highlight winning line (simplified - just show winner)."""
        # Could be enhanced to actually find and highlight the winning line
        pass

    def _get_player_name(self, player: int) -> str:
        """
        Get display name for player.

        Args:
            player: Player number

        Returns:
            Player display name
        """
        if player == 1:
            ai_name = self._get_ai_name(self.player1_ai)
            return f"Player 1 ({ai_name})"
        else:
            if self.game_mode == "human_vs_ai":
                return "Player 2 (Human)"
            else:
                ai_name = self._get_ai_name(self.player2_ai)
                return f"Player 2 ({ai_name})"

    def _get_ai_name(self, ai) -> str:
        """
        Get AI type name.

        Args:
            ai: AI instance

        Returns:
            AI type name
        """
        if isinstance(ai, QuantumAI):
            return "Quantum AI"
        elif isinstance(ai, MinimaxAI):
            return "Minimax"
        elif isinstance(ai, MCTS_AI):
            return "MCTS"
        return "Unknown"

    def _update_info(self, text: str):
        """
        Update information label.

        Args:
            text: Information text to display
        """
        self.info_label.config(text=text)

    def _update_stats_display(self):
        """Update statistics display."""
        self.stats_text.config(state=tk.NORMAL)
        self.stats_text.delete(1.0, tk.END)

        stats_str = f"""
Games Played:    {self.stats['games_played']}

Player 1 Wins:   {self.stats['player1_wins']}
Player 2 Wins:   {self.stats['player2_wins']}
Draws:           {self.stats['draws']}

Win Rate (P1):   {self._calculate_win_rate(1):.1f}%
Win Rate (P2):   {self._calculate_win_rate(2):.1f}%
"""
        self.stats_text.insert(1.0, stats_str)
        self.stats_text.config(state=tk.DISABLED)

    def _calculate_win_rate(self, player: int) -> float:
        """
        Calculate win rate for a player.

        Args:
            player: Player number

        Returns:
            Win rate percentage
        """
        if self.stats['games_played'] == 0:
            return 0.0

        wins = self.stats['player1_wins'] if player == 1 else self.stats['player2_wins']
        return (wins / self.stats['games_played']) * 100

    def _run_quick_comparison(self):
        """Run a quick 10-game comparison with current AI selection."""
        ai1_type = self.player1_ai_var.get()
        ai2_type = self.player2_ai_var.get()

        # Disable button
        self.quick_compare_btn.config(state=tk.DISABLED, text="Running...")

        # Clear results
        self.quick_result_text.config(state=tk.NORMAL)
        self.quick_result_text.delete(1.0, tk.END)
        self.quick_result_text.insert(tk.END, f"Running {ai1_type.upper()} vs {ai2_type.upper()}...\n")
        self.quick_result_text.config(state=tk.DISABLED)

        # Run in thread
        thread = threading.Thread(target=self._run_quick_comparison_thread,
                                 args=(ai1_type, ai2_type))
        thread.daemon = True
        thread.start()

    def _run_quick_comparison_thread(self, ai1_type: str, ai2_type: str):
        """Run quick comparison in background."""
        num_games = 10
        results = {
            'player1_wins': 0,
            'player2_wins': 0,
            'draws': 0,
            'total_moves': 0,
            'total_time': 0.0
        }

        for i in range(num_games):
            winner, moves, game_time = self._play_comparison_game(ai1_type, ai2_type)

            if winner == 1:
                results['player1_wins'] += 1
            elif winner == 2:
                results['player2_wins'] += 1
            else:
                results['draws'] += 1

            results['total_moves'] += moves
            results['total_time'] += game_time

        # Display results
        self.root.after(0, self._display_quick_results, ai1_type, ai2_type, results, num_games)

    def _display_quick_results(self, ai1_type: str, ai2_type: str, results: Dict, num_games: int):
        """Display quick comparison results."""
        self.quick_result_text.config(state=tk.NORMAL)
        self.quick_result_text.delete(1.0, tk.END)

        p1_wins = results['player1_wins']
        p2_wins = results['player2_wins']
        draws = results['draws']
        avg_moves = results['total_moves'] / num_games
        avg_time = results['total_time'] / num_games

        result_text = f"""
{ai1_type.upper()} vs {ai2_type.upper()}
{'=' * 35}

Games:          {num_games}
P1 Wins:        {p1_wins} ({p1_wins/num_games*100:.0f}%)
P2 Wins:        {p2_wins} ({p2_wins/num_games*100:.0f}%)
Draws:          {draws} ({draws/num_games*100:.0f}%)
Avg Moves:      {avg_moves:.1f}
Avg Time:       {avg_time:.2f}s

"""
        if p1_wins > p2_wins:
            result_text += f"Winner: {ai1_type.upper()} (+{p1_wins - p2_wins})"
        elif p2_wins > p1_wins:
            result_text += f"Winner: {ai2_type.upper()} (+{p2_wins - p1_wins})"
        else:
            result_text += "Result: TIED"

        self.quick_result_text.insert(tk.END, result_text)
        self.quick_result_text.config(state=tk.DISABLED)

        self.quick_compare_btn.config(state=tk.NORMAL, text="Quick Compare (10 Games)")

    def _run_comparison(self):
        """Run AI comparison in background thread."""
        if self.comparison_running:
            messagebox.showinfo("Comparison Running", "A comparison is already in progress.")
            return

        # Get selected matchups
        selected_matchups = []
        matchup_map = {
            "minimax_vs_minimax": ("minimax", "minimax"),
            "minimax_vs_mcts": ("minimax", "mcts"),
            "minimax_vs_quantum": ("minimax", "quantum"),
            "mcts_vs_quantum": ("mcts", "quantum"),
            "quantum_vs_quantum": ("quantum", "quantum")
        }

        for key, var in self.matchup_vars.items():
            if var.get():
                selected_matchups.append((key, matchup_map[key]))

        if not selected_matchups:
            messagebox.showwarning("No Selection", "Please select at least one matchup to compare.")
            return

        num_games = self.num_comparison_games.get()

        # Clear results
        self.comparison_text.config(state=tk.NORMAL)
        self.comparison_text.delete(1.0, tk.END)
        self.comparison_text.config(state=tk.DISABLED)

        # Add header
        self._add_comparison_text("=" * 60 + "\n", "header")
        self._add_comparison_text("AI COMPARISON - Running Tests\n", "header")
        self._add_comparison_text("=" * 60 + "\n\n", "header")
        self._add_comparison_text(f"Games per matchup: {num_games}\n")
        self._add_comparison_text(f"Total matchups: {len(selected_matchups)}\n\n")

        # Disable button
        self.run_comparison_btn.config(state=tk.DISABLED, text="RUNNING...")
        self.comparison_running = True

        # Run in thread
        thread = threading.Thread(target=self._run_comparison_thread,
                                 args=(selected_matchups, num_games))
        thread.daemon = True
        thread.start()

    def _run_comparison_thread(self, matchups: List, num_games: int):
        """Run comparison in background thread."""
        results = {}

        for i, (key, (ai1_type, ai2_type)) in enumerate(matchups):
            # Update status
            self.root.after(0, self._add_comparison_text,
                          f"\n[{i+1}/{len(matchups)}] Running: {ai1_type.upper()} vs {ai2_type.upper()}\n",
                          "matchup")

            # Run games
            matchup_results = {
                'player1_wins': 0,
                'player2_wins': 0,
                'draws': 0,
                'total_moves': 0,
                'total_time': 0.0
            }

            for game_num in range(num_games):
                winner, moves, game_time = self._play_comparison_game(ai1_type, ai2_type)

                if winner == 1:
                    matchup_results['player1_wins'] += 1
                elif winner == 2:
                    matchup_results['player2_wins'] += 1
                else:
                    matchup_results['draws'] += 1

                matchup_results['total_moves'] += moves
                matchup_results['total_time'] += game_time

                # Update progress
                progress = f"  Game {game_num + 1}/{num_games} completed\r"
                self.root.after(0, self._add_comparison_text, progress)

            self.root.after(0, self._add_comparison_text, "\n")
            results[key] = (ai1_type, ai2_type, matchup_results)

        # Display results
        self.root.after(0, self._display_comparison_results, results, num_games)
        self.root.after(0, self._comparison_complete)

    def _play_comparison_game(self, ai1_type: str, ai2_type: str) -> Tuple[int, int, float]:
        """Play a single comparison game without UI updates."""
        board = GameBoard()

        # Create AIs
        if ai1_type == "quantum":
            ai1 = QuantumAI(1, classical_mode='minimax')
        elif ai1_type == "minimax":
            ai1 = MinimaxAI(1, max_depth=3)
        else:
            ai1 = MCTS_AI(1, iterations=800)

        if ai2_type == "quantum":
            ai2 = QuantumAI(2, classical_mode='minimax')
        elif ai2_type == "minimax":
            ai2 = MinimaxAI(2, max_depth=3)
        else:
            ai2 = MCTS_AI(2, iterations=800)

        if isinstance(ai1, QuantumAI):
            ai1.reset()
        if isinstance(ai2, QuantumAI):
            ai2.reset()

        current_player = 1
        moves = 0
        start_time = time.time()

        while not board.is_game_over() and moves < 25:
            if current_player == 1:
                move = ai1.get_move(board)
            else:
                move = ai2.get_move(board)

            board.make_move(move[0], move[1], current_player)
            moves += 1
            current_player = 3 - current_player

        game_time = time.time() - start_time
        winner = board.check_winner()
        if winner is None:
            winner = 0

        return winner, moves, game_time

    def _add_comparison_text(self, text: str, tag: str = None):
        """Add text to comparison results."""
        self.comparison_text.config(state=tk.NORMAL)
        if tag:
            self.comparison_text.insert(tk.END, text, tag)
        else:
            self.comparison_text.insert(tk.END, text)
        self.comparison_text.see(tk.END)
        self.comparison_text.config(state=tk.DISABLED)

    def _display_comparison_results(self, results: Dict, num_games: int):
        """Display detailed comparison results."""
        self._add_comparison_text("\n" + "=" * 60 + "\n", "header")
        self._add_comparison_text("COMPARISON RESULTS\n", "header")
        self._add_comparison_text("=" * 60 + "\n\n", "header")

        # Display each matchup
        for key, (ai1_type, ai2_type, stats) in results.items():
            self._add_comparison_text(f"\n{'-' * 60}\n", "matchup")
            self._add_comparison_text(f"{ai1_type.upper()} vs {ai2_type.upper()}\n", "matchup")
            self._add_comparison_text(f"{'-' * 60}\n", "matchup")

            p1_wins = stats['player1_wins']
            p2_wins = stats['player2_wins']
            draws = stats['draws']
            avg_moves = stats['total_moves'] / num_games
            avg_time = stats['total_time'] / num_games

            p1_win_rate = (p1_wins / num_games) * 100
            p2_win_rate = (p2_wins / num_games) * 100
            draw_rate = (draws / num_games) * 100

            self._add_comparison_text(f"Total Games:        {num_games}\n")
            self._add_comparison_text(f"\n")
            self._add_comparison_text(f"Player 1 ({ai1_type}):\n", "winner" if p1_wins > p2_wins else None)
            self._add_comparison_text(f"  Wins:             {p1_wins} ({p1_win_rate:.1f}%)\n")
            self._add_comparison_text(f"\n")
            self._add_comparison_text(f"Player 2 ({ai2_type}):\n", "winner" if p2_wins > p1_wins else None)
            self._add_comparison_text(f"  Wins:             {p2_wins} ({p2_win_rate:.1f}%)\n")
            self._add_comparison_text(f"\n")
            self._add_comparison_text(f"Draws:              {draws} ({draw_rate:.1f}%)\n")
            self._add_comparison_text(f"Avg Moves/Game:     {avg_moves:.1f}\n")
            self._add_comparison_text(f"Avg Time/Game:      {avg_time:.2f}s\n")

            # Determine winner
            if p1_wins > p2_wins:
                self._add_comparison_text(f"\nWinner: {ai1_type.upper()} ", "winner")
                self._add_comparison_text(f"(+{p1_wins - p2_wins} games)\n", "winner")
            elif p2_wins > p1_wins:
                self._add_comparison_text(f"\nWinner: {ai2_type.upper()} ", "winner")
                self._add_comparison_text(f"(+{p2_wins - p1_wins} games)\n", "winner")
            else:
                self._add_comparison_text(f"\nResult: TIED\n")

        # Summary
        self._add_comparison_text("\n\n" + "=" * 60 + "\n", "header")
        self._add_comparison_text("SUMMARY\n", "header")
        self._add_comparison_text("=" * 60 + "\n", "header")

        # Overall performance analysis
        ai_performance = {}
        for key, (ai1_type, ai2_type, stats) in results.items():
            if ai1_type not in ai_performance:
                ai_performance[ai1_type] = {'wins': 0, 'games': 0}
            if ai2_type not in ai_performance:
                ai_performance[ai2_type] = {'wins': 0, 'games': 0}

            ai_performance[ai1_type]['wins'] += stats['player1_wins']
            ai_performance[ai1_type]['games'] += num_games
            ai_performance[ai2_type]['wins'] += stats['player2_wins']
            ai_performance[ai2_type]['games'] += num_games

        self._add_comparison_text("\nOverall Win Rates:\n")
        for ai_type in sorted(ai_performance.keys()):
            perf = ai_performance[ai_type]
            win_rate = (perf['wins'] / perf['games']) * 100 if perf['games'] > 0 else 0
            self._add_comparison_text(f"  {ai_type.upper()}: {win_rate:.1f}% ({perf['wins']}/{perf['games']} games)\n")

    def _comparison_complete(self):
        """Called when comparison is complete."""
        self.comparison_running = False
        self.run_comparison_btn.config(state=tk.NORMAL, text="RUN COMPARISON")
        self._add_comparison_text("\n\nComparison complete!\n", "header")

    def _reset_statistics(self):
        """Reset all statistics."""
        if messagebox.askyesno("Reset Statistics", "Are you sure you want to reset all statistics?"):
            self.stats = {
                'player1_wins': 0,
                'player2_wins': 0,
                'draws': 0,
                'games_played': 0
            }
            self._update_stats_display()


def main():
    """Main entry point for the application."""
    root = tk.Tk()
    app = TicTacToeUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
