# Quick Start Guide

## Running the Game

### Start the GUI
```bash
python game_ui.py
```

## Quick Play Guide

### Human vs AI Mode
1. Select "Human vs AI" mode
2. Choose AI type for Player 1 (you'll be Player 2)
3. Click "Start New Game"
4. Click cells to place your moves (you're O)
5. Watch the AI respond (it's X)

### AI vs AI Mode (Watch AIs Battle)
1. Select "AI vs AI" mode
2. Choose AI type for Player 1 (X)
3. Choose AI type for Player 2 (O)
4. Click "Start New Game"
5. Watch the AIs play automatically

## AI Types Explained

### Quantum AI 🚀
- Uses simulated Grover's algorithm for first move
- Places first move in quantum superposition
- Amplifies best move using quantum principles
- Falls back to classical AI after first move
- **Best for**: Demonstrating quantum concepts

### Minimax 🎯
- Deterministic perfect-play algorithm
- Explores game tree exhaustively
- Guaranteed optimal moves (within depth limit)
- **Best for**: Strong, predictable play

### MCTS (Monte Carlo Tree Search) 🎲
- Probabilistic search using simulations
- Balances exploration vs exploitation
- Adapts to opponent's style
- **Best for**: Flexible, adaptive play

## Observing Quantum Effects

When Quantum AI makes its first move:
1. Watch for **orange highlighting** on cells
2. These are the cells in quantum superposition
3. The move "collapses" to one cell after measurement
4. Information panel shows superposition details

## Tips

- Start with Quantum vs Minimax to see the contrast
- Try AI vs AI with different combinations
- Watch the statistics to see which AI performs better
- Reset statistics to start fresh experiments

## Troubleshooting

**Problem**: Game is slow
- **Solution**: Reduce AI complexity in the settings or source code

**Problem**: Import errors
- **Solution**: Run `pip install -r requirements.txt`

**Problem**: Test failures
- **Solution**: Check Python version (needs 3.7+)

## Next Steps

- Read the full [README.md](README.md) for detailed explanations
- Modify AI parameters in source files for experimentation
- Try different AI combinations and observe strategies

Enjoy exploring quantum vs classical AI! 🎮⚛️
