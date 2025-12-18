# Quantum vs Classical AI Tic-Tac-Toe

> **Educational project comparing Quantum-inspired AI with Classical AI algorithms**

## 🎮 What Is This?

A 5×5 Tic-Tac-Toe game (4-in-a-row wins) featuring three AI types:
1. **Quantum AI** - Uses simulated Grover's algorithm
2. **Minimax AI** - Classical optimal play with alpha-beta pruning
3. **MCTS AI** - Monte Carlo Tree Search

Watch them battle with **live commentary**, or play yourself!

---

## ⚡ Quick Start

### Install
```bash
pip install numpy
```

### Run
```bash
# Enhanced UI with Live Gameplay & Comparison (RECOMMENDED!)
python game_ui.py

# Demo with commentary (BEST for presentations!)
python demo_gameplay.py

# Command-line statistics and analysis
python ai_comparison.py
```

---

## 🎬 Demo Mode

### Features
- ✅ Auto-plays AI vs AI games
- ✅ Live commentary explaining moves
- ✅ Quantum effects visualization (orange highlighting)
- ✅ Adjustable speed: Slow (3s) / Normal (1.5s) / Fast (0.5s)
- ✅ Pause/Resume control
- ✅ Move history log

### How to Use
1. Run `python demo_gameplay.py`
2. (Optional) Select AI types and speed
3. Click **"▶ Start Demo"**
4. Watch and learn!

Perfect for:
- 📊 Presentations
- 🎓 Teaching
- 📹 Recording videos
- 👥 Demos

---

## 🎯 Results Summary

Based on 10-game comparisons:

| Matchup | Player 1 Wins | Player 2 Wins | Draws |
|---------|--------------|---------------|-------|
| **Quantum vs Minimax** | 40% | 50% | 10% |
| **Quantum vs MCTS** | 80% | 10% | 10% |
| **Minimax vs MCTS** | 80% | 10% | 10% |

### Key Findings
- **Minimax**: Most consistent (50-80% win rate)
- **Quantum AI**: Strong vs MCTS (80%), competitive vs Minimax (40%)
- **MCTS**: Underperforms (10% win rate) - needs tuning
- **Games**: Average 13-17 moves (faster with 4-in-a-row)

---

## 🔬 How It Works

### Quantum-Inspired AI
**First Move Only**:
1. Creates superposition of 2 candidate positions
2. Uses Grover's algorithm to amplify better move
3. Measures/collapses to single position (probabilistic)
4. Visual: Orange highlighting on both candidates

**Subsequent Moves**: Falls back to classical Minimax

### Classical Minimax AI
- Deterministic optimal play
- Alpha-beta pruning for efficiency
- Heuristic evaluation for non-terminal states
- Depth-limited search (depth=3)

### MCTS AI
- Probabilistic tree search
- UCB1 formula for node selection
- Random game simulations
- 800 iterations per move

---

## 📊 What You Can Do

### 1. Enhanced UI - Live Gameplay & Comparison (NEW!)
```bash
python game_ui.py
```
**Two Tabs:**
- **Live Gameplay Tab**: Watch AI vs AI battles with visualization
  - Real-time game board display
  - Quantum effect visualization (superposition highlighting)
  - Session statistics with win rates
  - Quick Comparison button (run 10 games instantly)
  - Clean, focused interface

- **AI Comparison Tab**: Run bulk comparisons
  - Select matchups: Classical vs Classical, Classical vs Quantum Hybrid
  - Configure game count (5-100 games)
  - View detailed win rate statistics
  - Compare overall AI performance across multiple matchups

### 2. Watch Demo with Commentary
```bash
python demo_gameplay.py
```
See AI strategies explained move-by-move

### 3. Play Yourself
```bash
python game_ui.py
```
- Human vs AI mode (in Live Gameplay tab)
- Choose opponent type
- Try to win!

### 4. Run Command-Line Statistical Analysis
```bash
python ai_comparison.py
```
Enter number of games → Get:
- Win rates
- Performance metrics
- Detailed analysis
- Discussion points

### 4. Test Components
```bash
python test_game.py
```
Verify all systems working

---

## 🎓 Educational Value

### Learn About
- **Quantum Computing**: Grover's algorithm, superposition, measurement
- **Classical AI**: Minimax, alpha-beta pruning, heuristics
- **Probabilistic AI**: MCTS, UCB1, tree search
- **Algorithm Comparison**: Performance, strategies, trade-offs

### See In Action
- Quantum superposition (orange cells)
- Optimal play patterns (Minimax)
- Exploratory behavior (MCTS)
- Strategic decision-making

---

## 📁 Project Structure

```
Core AI Files:
├── game_board.py       - 5×5 board, 4-in-a-row logic
├── minimax_ai.py       - Minimax with alpha-beta pruning
├── mcts_ai.py          - Monte Carlo Tree Search
└── quantum_ai.py       - Grover's algorithm simulation

User Interfaces:
├── demo_gameplay.py    - Auto-play with commentary ⭐
├── game_ui.py          - Interactive GUI
└── ai_comparison.py    - Statistical analysis

Testing:
└── test_game.py        - Component tests

Docs:
├── START_HERE.md       - Quick guide (recommended!)
├── README_SIMPLE.md    - This file
└── README.md           - Full documentation
```

---

## 🎨 Visual Guide

### Demo Mode Layout
```
┌──────────────────────┬───────────────────────────┐
│   Game Board (5×5)   │   Live Commentary         │
│                      │   • Move analysis         │
│   X O . . .         │   • Strategy insights     │
│   . X O . .         │   • Quantum effects       │
│   . . X . .         │                           │
│                      │   Move History            │
│   Controls:          │   • All moves logged      │
│   [▶] [⏸] [↻]       │   • Time stamped          │
└──────────────────────┴───────────────────────────┘
```

### Colors
- 🔵 **Player 1 (X)** - Blue
- 🔴 **Player 2 (O)** - Red
- 🟡 **Last move** - Yellow flash
- 🟠 **Quantum superposition** - Orange highlight

---

## 💡 Tips for Best Results

### For Presentations
1. Use **demo_gameplay.py**
2. Choose **Normal** or **Slow** speed
3. Select **Quantum vs Minimax** (competitive)
4. Point out **orange quantum effect**
5. Explain commentary as it plays

### For Research/Reports
1. Run **ai_comparison.py** with 50+ games
2. Copy results and analysis
3. Include win rate tables
4. Discuss findings
5. Reference code structure

### For Learning
1. Start with **demo_gameplay.py** (Slow speed)
2. Watch different matchups
3. Read the commentary
4. Try playing in **game_ui.py**
5. Experiment with AI types

---

## ⚙️ Customization

### Adjust AI Strength

**Minimax** (in minimax_ai.py):
```python
MinimaxAI(player, max_depth=4)  # Default: 3
```

**MCTS** (in mcts_ai.py):
```python
MCTS_AI(player, iterations=2000)  # Default: 800
```

### Change Win Condition

**In game_board.py**, line 89:
```python
range(4)  # Current: 4-in-a-row
range(3)  # Change to: 3-in-a-row
range(5)  # Change to: 5-in-a-row
```

---

## 📚 Documentation

### Essential Reading
- **[START_HERE.md](START_HERE.md)** - All you need for demos and play
- **README_SIMPLE.md** - This file (overview)

### Full Documentation
- **[README.md](README.md)** - Complete technical guide
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - System design
- **[INDEX.md](INDEX.md)** - File navigation

### Specialized Guides
- **[QUICKSTART.md](QUICKSTART.md)** - 3-step installation
- **[DEMO_GUIDE.md](DEMO_GUIDE.md)** - Demo mode tutorial
- **[HOW_TO_COMPARE_AIS.md](HOW_TO_COMPARE_AIS.md)** - Comparison guide
- **[COMPARISON_REPORT.md](COMPARISON_REPORT.md)** - Sample results

---

## ❓ FAQ

**Q: Which Python version?**
A: Python 3.7 or higher

**Q: What dependencies?**
A: Just NumPy: `pip install numpy`

**Q: How long do games take?**
A: 13-17 moves average, 30-60 seconds in demo mode

**Q: Can I play against the AI?**
A: Yes! Run `game_ui.py` and select "Human vs AI"

**Q: How does quantum AI work?**
A: It uses Grover's algorithm simulation for the first move (superposition + amplitude amplification), then classical AI for the rest

**Q: Why 4-in-a-row instead of 5?**
A: Faster games, more aggressive play, better for demos

**Q: Are results deterministic?**
A: Minimax: Yes. MCTS: No (probabilistic). Quantum: No (probabilistic first move)

---

## 🏆 Summary

This project demonstrates:
- ✅ **Quantum computing concepts** in game AI
- ✅ **Classical algorithms** (Minimax, MCTS)
- ✅ **Algorithm comparison** with statistics
- ✅ **Visual demonstration** of quantum effects
- ✅ **Educational value** with commentary
- ✅ **Interactive gameplay**
- ✅ **Professional code quality**

**Perfect for**: Course projects, presentations, learning AI/quantum computing, research

---

## 🚀 Get Started Now

```bash
# One command to see it all:
python demo_gameplay.py
```

Then click **"▶ Start Demo"** and watch the magic! ✨

---

**Questions?** Check [START_HERE.md](START_HERE.md) for quick answers!

**Need full details?** See [README.md](README.md) for everything!

Enjoy exploring quantum vs classical AI! 🎮⚛️
