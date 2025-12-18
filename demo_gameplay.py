"""
Enhanced Demo Mode - AI vs AI Gameplay with Commentary
Shows detailed move-by-move analysis and strategy explanations
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
from typing import Optional, Tuple

from game_board import GameBoard
from minimax_ai import MinimaxAI
from mcts_ai import MCTS_AI
from quantum_ai import QuantumAI


class DemoGameplayUI:
    """
    Demo mode UI showing AI vs AI gameplay with detailed commentary.
    Perfect for presentations and understanding AI strategies.
    """

    def __init__(self, root):
        """Initialize the demo UI."""
        self.root = root
        self.root.title("AI Gameplay Demo - Quantum vs Classical")
        self.root.geometry("1200x750")
        self.root.resizable(False, False)

        # Game state
        self.board = GameBoard()
        self.current_player = 1
        self.player1_ai = None
        self.player2_ai = None
        self.game_active = False
        self.move_count = 0
        self.move_delay = 1500  # milliseconds between moves
        self.paused = False

        # UI components
        self.buttons = []
        self.commentary_text = None
        self.move_log_text = None

        # Create UI
        self._create_ui()

    def _create_ui(self):
        """Create the demo UI layout."""
        # Title
        title_label = tk.Label(
            self.root,
            text="AI vs AI Gameplay Demo",
            font=("Arial", 22, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=15
        )
        title_label.pack(fill=tk.X)

        # Main container
        main_frame = tk.Frame(self.root, bg="#ecf0f1")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # Left side: Game board and controls
        left_frame = tk.Frame(main_frame, bg="#ecf0f1")
        left_frame.pack(side=tk.LEFT, padx=10)

        self._create_board(left_frame)
        self._create_controls(left_frame)

        # Right side: Commentary and move log
        right_frame = tk.Frame(main_frame, bg="#ecf0f1", width=500)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10)

        self._create_commentary(right_frame)
        self._create_move_log(right_frame)

    def _create_board(self, parent):
        """Create the game board display."""
        board_container = tk.Frame(parent, bg="#34495e", bd=5, relief=tk.RAISED)
        board_container.pack(pady=10)

        self.buttons = []
        for row in range(5):
            button_row = []
            for col in range(5):
                btn = tk.Label(
                    board_container,
                    text="",
                    font=("Arial", 28, "bold"),
                    width=4,
                    height=2,
                    bg="#ecf0f1",
                    relief=tk.RAISED,
                    bd=2
                )
                btn.grid(row=row, column=col, padx=3, pady=3)
                button_row.append(btn)
            self.buttons.append(button_row)

    def _create_controls(self, parent):
        """Create control panel."""
        control_frame = tk.LabelFrame(
            parent,
            text="Demo Controls",
            font=("Arial", 12, "bold"),
            bg="#ecf0f1",
            fg="#2c3e50",
            padx=15,
            pady=15
        )
        control_frame.pack(fill=tk.X, pady=10)

        # AI Selection
        tk.Label(
            control_frame,
            text="Player 1 (X):",
            font=("Arial", 10, "bold"),
            bg="#ecf0f1"
        ).grid(row=0, column=0, sticky=tk.W, pady=5)

        self.player1_var = tk.StringVar(value="quantum")
        p1_combo = ttk.Combobox(
            control_frame,
            textvariable=self.player1_var,
            values=["quantum", "minimax", "mcts"],
            state="readonly",
            width=15
        )
        p1_combo.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(
            control_frame,
            text="Player 2 (O):",
            font=("Arial", 10, "bold"),
            bg="#ecf0f1"
        ).grid(row=1, column=0, sticky=tk.W, pady=5)

        self.player2_var = tk.StringVar(value="minimax")
        p2_combo = ttk.Combobox(
            control_frame,
            textvariable=self.player2_var,
            values=["quantum", "minimax", "mcts"],
            state="readonly",
            width=15
        )
        p2_combo.grid(row=1, column=1, padx=10, pady=5)

        # Speed Control
        tk.Label(
            control_frame,
            text="Game Speed:",
            font=("Arial", 10, "bold"),
            bg="#ecf0f1"
        ).grid(row=2, column=0, sticky=tk.W, pady=5)

        self.speed_var = tk.StringVar(value="Normal")
        speed_combo = ttk.Combobox(
            control_frame,
            textvariable=self.speed_var,
            values=["Slow (3s)", "Normal (1.5s)", "Fast (0.5s)"],
            state="readonly",
            width=15
        )
        speed_combo.grid(row=2, column=1, padx=10, pady=5)
        speed_combo.bind("<<ComboboxSelected>>", self._on_speed_change)

        # Buttons
        btn_frame = tk.Frame(control_frame, bg="#ecf0f1")
        btn_frame.grid(row=3, column=0, columnspan=2, pady=10)

        self.start_btn = tk.Button(
            btn_frame,
            text="START DEMO",
            font=("Arial", 11, "bold"),
            bg="#27ae60",
            fg="white",
            command=self._start_demo,
            width=15,
            height=2,
            cursor="hand2",
            relief=tk.RAISED,
            bd=3
        )
        self.start_btn.grid(row=0, column=0, padx=5, pady=5)

        self.pause_btn = tk.Button(
            btn_frame,
            text="PAUSE",
            font=("Arial", 11, "bold"),
            bg="#f39c12",
            fg="white",
            command=self._toggle_pause,
            width=15,
            height=2,
            cursor="hand2",
            state=tk.DISABLED,
            relief=tk.RAISED,
            bd=3
        )
        self.pause_btn.grid(row=0, column=1, padx=5, pady=5)

        self.reset_btn = tk.Button(
            btn_frame,
            text="RESET",
            font=("Arial", 11, "bold"),
            bg="#e74c3c",
            fg="white",
            command=self._reset_game,
            width=32,
            height=1,
            cursor="hand2",
            relief=tk.RAISED,
            bd=3
        )
        self.reset_btn.grid(row=1, column=0, columnspan=2, pady=5)

    def _create_commentary(self, parent):
        """Create commentary panel."""
        commentary_frame = tk.LabelFrame(
            parent,
            text="Live Commentary",
            font=("Arial", 12, "bold"),
            bg="#ecf0f1",
            fg="#2c3e50",
            padx=10,
            pady=10
        )
        commentary_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Scrollbar
        scrollbar = tk.Scrollbar(commentary_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.commentary_text = tk.Text(
            commentary_frame,
            height=12,
            font=("Arial", 10),
            bg="#fff",
            fg="#2c3e50",
            wrap=tk.WORD,
            yscrollcommand=scrollbar.set,
            state=tk.DISABLED
        )
        self.commentary_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.commentary_text.yview)

        # Configure tags for colored text
        self.commentary_text.tag_config("header", font=("Arial", 11, "bold"), foreground="#2c3e50")
        self.commentary_text.tag_config("player1", foreground="#3498db", font=("Arial", 10, "bold"))
        self.commentary_text.tag_config("player2", foreground="#e74c3c", font=("Arial", 10, "bold"))
        self.commentary_text.tag_config("quantum", foreground="#9b59b6", font=("Arial", 10, "italic"))
        self.commentary_text.tag_config("analysis", foreground="#16a085")

    def _create_move_log(self, parent):
        """Create move history log."""
        log_frame = tk.LabelFrame(
            parent,
            text="Move History",
            font=("Arial", 12, "bold"),
            bg="#ecf0f1",
            fg="#2c3e50",
            padx=10,
            pady=10
        )
        log_frame.pack(fill=tk.BOTH, expand=True)

        # Scrollbar
        scrollbar = tk.Scrollbar(log_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.move_log_text = tk.Text(
            log_frame,
            height=10,
            font=("Courier", 9),
            bg="#fff",
            fg="#2c3e50",
            wrap=tk.NONE,
            yscrollcommand=scrollbar.set,
            state=tk.DISABLED
        )
        self.move_log_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.move_log_text.yview)

    def _add_commentary(self, text: str, tag: str = None):
        """Add text to commentary panel."""
        self.commentary_text.config(state=tk.NORMAL)
        if tag:
            self.commentary_text.insert(tk.END, text, tag)
        else:
            self.commentary_text.insert(tk.END, text)
        self.commentary_text.insert(tk.END, "\n\n")
        self.commentary_text.see(tk.END)
        self.commentary_text.config(state=tk.DISABLED)

    def _add_move_log(self, text: str):
        """Add entry to move log."""
        self.move_log_text.config(state=tk.NORMAL)
        self.move_log_text.insert(tk.END, text + "\n")
        self.move_log_text.see(tk.END)
        self.move_log_text.config(state=tk.DISABLED)

    def _on_speed_change(self, event=None):
        """Handle speed change."""
        speed = self.speed_var.get()
        if "Slow" in speed:
            self.move_delay = 3000
        elif "Fast" in speed:
            self.move_delay = 500
        else:
            self.move_delay = 1500

    def _start_demo(self):
        """Start the AI vs AI demo."""
        # Clear previous game
        self.board.reset()
        self.move_count = 0
        self._update_board_display()

        # Clear commentary and log
        self.commentary_text.config(state=tk.NORMAL)
        self.commentary_text.delete(1.0, tk.END)
        self.commentary_text.config(state=tk.DISABLED)

        self.move_log_text.config(state=tk.NORMAL)
        self.move_log_text.delete(1.0, tk.END)
        self.move_log_text.config(state=tk.DISABLED)

        # Create AIs
        p1_type = self.player1_var.get()
        p2_type = self.player2_var.get()

        self.player1_ai = self._create_ai(p1_type, 1)
        self.player2_ai = self._create_ai(p2_type, 2)

        if isinstance(self.player1_ai, QuantumAI):
            self.player1_ai.reset()
        if isinstance(self.player2_ai, QuantumAI):
            self.player2_ai.reset()

        # Add intro commentary
        self._add_commentary(f"🎮 GAME START: {p1_type.upper()} (X) vs {p2_type.upper()} (O)", "header")
        self._add_commentary(f"Board: 5×5 | Win: 4 in a row | Speed: {self.speed_var.get()}")

        # Update UI state
        self.game_active = True
        self.current_player = 1
        self.paused = False
        self.start_btn.config(state=tk.DISABLED)
        self.pause_btn.config(state=tk.NORMAL, text="⏸ Pause")

        # Start game loop
        self.root.after(1000, self._play_next_move)

    def _create_ai(self, ai_type: str, player: int):
        """Create AI instance."""
        if ai_type == 'quantum':
            return QuantumAI(player, classical_mode='minimax')
        elif ai_type == 'minimax':
            return MinimaxAI(player, max_depth=3)
        else:  # mcts
            return MCTS_AI(player, iterations=800)

    def _play_next_move(self):
        """Play the next move in the demo."""
        if not self.game_active or self.paused:
            return

        if self.board.is_game_over():
            self._end_game()
            return

        # Get current AI
        current_ai = self.player1_ai if self.current_player == 1 else self.player2_ai
        ai_name = self._get_ai_name(current_ai)
        player_symbol = "X" if self.current_player == 1 else "O"

        # Add commentary
        self._add_commentary(
            f"{'─'*40}\n🤔 {player_symbol} ({ai_name}) is thinking...",
            "player1" if self.current_player == 1 else "player2"
        )

        # Get move in thread
        thread = threading.Thread(target=self._get_ai_move_threaded, args=(current_ai,))
        thread.daemon = True
        thread.start()

    def _get_ai_move_threaded(self, ai):
        """Get AI move in background thread."""
        move = ai.get_move(self.board)
        self.root.after(0, self._execute_move, move, ai)

    def _execute_move(self, move: Tuple[int, int], ai):
        """Execute the move and update UI."""
        row, col = move
        self.move_count += 1

        # Make the move
        self.board.make_move(row, col, self.current_player)

        # Update display
        self._update_board_display()
        self._highlight_last_move(row, col)

        # Add move log
        player_symbol = "X" if self.current_player == 1 else "O"
        ai_name = self._get_ai_name(ai)
        self._add_move_log(f"Move {self.move_count}: {player_symbol} → ({row},{col}) [{ai_name}]")

        # Add detailed commentary
        self._add_move_commentary(move, ai)

        # Check for quantum effect
        if isinstance(ai, QuantumAI):
            quantum_info = ai.get_quantum_info()
            if quantum_info['superposition_cells'] and quantum_info['measured_cell']:
                self._highlight_quantum_move(quantum_info)

        # Check game over
        if self.board.is_game_over():
            self.root.after(self.move_delay, self._end_game)
            return

        # Switch player and continue
        self.current_player = 3 - self.current_player
        self.root.after(self.move_delay, self._play_next_move)

    def _add_move_commentary(self, move: Tuple[int, int], ai):
        """Add detailed commentary about the move."""
        row, col = move
        ai_name = self._get_ai_name(ai)

        # Analyze move position
        if row == 2 and col == 2:
            analysis = "🎯 Center control - strong opening!"
        elif (row, col) in [(1,1), (1,3), (3,1), (3,3)]:
            analysis = "⚡ Corner strategy - attacking position"
        else:
            analysis = "📍 Strategic placement"

        self._add_commentary(f"✓ Move executed: Row {row}, Col {col}", "analysis")
        self._add_commentary(f"  {analysis}")

        # Special quantum commentary
        if isinstance(ai, QuantumAI) and not ai.first_move_made:
            self._add_commentary(
                "🌟 QUANTUM MOVE: Using Grover's algorithm...\n"
                "  - Creating superposition of candidates\n"
                "  - Amplifying best move amplitude\n"
                "  - Measuring to collapse state",
                "quantum"
            )

    def _highlight_last_move(self, row: int, col: int):
        """Highlight the last move."""
        self.buttons[row][col].config(bg="#f1c40f")  # Yellow highlight
        self.root.after(1000, lambda: self._reset_cell_color(row, col))

    def _reset_cell_color(self, row: int, col: int):
        """Reset cell color after highlight."""
        if self.board.board[row, col] != 0:
            self.buttons[row][col].config(bg="#ecf0f1")

    def _highlight_quantum_move(self, quantum_info: dict):
        """Highlight quantum superposition cells."""
        superposition = quantum_info['superposition_cells']
        measured = quantum_info['measured_cell']

        for cell in superposition:
            row, col = cell
            if cell != measured:
                self.buttons[row][col].config(bg="#e67e22")  # Orange

        self.root.after(2000, self._reset_quantum_colors)

    def _reset_quantum_colors(self):
        """Reset quantum highlighting."""
        for row in range(5):
            for col in range(5):
                if self.board.board[row, col] == 0:
                    self.buttons[row][col].config(bg="#ecf0f1")

    def _update_board_display(self):
        """Update board visual display."""
        symbols = {0: "", 1: "X", 2: "O"}
        colors = {0: "#ecf0f1", 1: "#3498db", 2: "#e74c3c"}

        for row in range(5):
            for col in range(5):
                value = self.board.board[row, col]
                self.buttons[row][col].config(text=symbols[value], fg=colors[value])

    def _end_game(self):
        """Handle game end."""
        self.game_active = False
        winner = self.board.check_winner()

        if winner:
            winner_name = self._get_ai_name(
                self.player1_ai if winner == 1 else self.player2_ai
            )
            symbol = "X" if winner == 1 else "O"
            self._add_commentary(
                f"\n{'='*40}\n🏆 GAME OVER! {symbol} ({winner_name}) WINS!\n{'='*40}",
                "header"
            )
        else:
            self._add_commentary(
                f"\n{'='*40}\n🤝 GAME OVER! It's a DRAW!\n{'='*40}",
                "header"
            )

        self._add_commentary(f"Total moves: {self.move_count}")

        # Update UI state
        self.start_btn.config(state=tk.NORMAL)
        self.pause_btn.config(state=tk.DISABLED)

    def _toggle_pause(self):
        """Toggle pause state."""
        self.paused = not self.paused
        if self.paused:
            self.pause_btn.config(text="RESUME")
            self._add_commentary("Game paused", "header")
        else:
            self.pause_btn.config(text="PAUSE")
            self._add_commentary("Game resumed", "header")
            self.root.after(500, self._play_next_move)

    def _reset_game(self):
        """Reset the game."""
        self.game_active = False
        self.paused = False
        self.board.reset()
        self._update_board_display()

        self.commentary_text.config(state=tk.NORMAL)
        self.commentary_text.delete(1.0, tk.END)
        self.commentary_text.config(state=tk.DISABLED)

        self.move_log_text.config(state=tk.NORMAL)
        self.move_log_text.delete(1.0, tk.END)
        self.move_log_text.config(state=tk.DISABLED)

        self.start_btn.config(state=tk.NORMAL)
        self.pause_btn.config(state=tk.DISABLED, text="PAUSE")

        self._add_commentary("Ready to start demo!", "header")

    def _get_ai_name(self, ai) -> str:
        """Get AI type name."""
        if isinstance(ai, QuantumAI):
            return "Quantum AI"
        elif isinstance(ai, MinimaxAI):
            return "Minimax"
        elif isinstance(ai, MCTS_AI):
            return "MCTS"
        return "Unknown"


def main():
    """Main entry point."""
    root = tk.Tk()
    app = DemoGameplayUI(root)

    # Add initial message
    app._add_commentary("🎮 Welcome to AI Gameplay Demo!", "header")
    app._add_commentary(
        "This demo shows AI vs AI gameplay with live commentary.\n"
        "• Select AI types for both players\n"
        "• Choose game speed\n"
        "• Click 'Start Demo' to begin\n"
        "• Watch the strategies unfold!"
    )

    root.mainloop()


if __name__ == "__main__":
    main()
