# Sudoku CSP Solver

This project implements an efficient Sudoku solver by modeling the puzzle as a Constraint Satisfaction Problem (CSP) and applying AI heuristics (like MRV) to reduce the search space.

## Project Structure
- **requirements.txt**: Manages project dependencies (e.g., `pytest`).
- **src/sudoku/models.py**: Contains the `SudokuBoard` class for grid representation and validation.
- **src/sudoku/solvers.py**: Implements both the `BaselineSolver` (pure backtracking) and the `CSPSolver` (backtracking + MRV).
- **main.py**: CLI interface to run solvers, compare performance, and load puzzles from strings or files.
- **data/samples.txt**: A collection of sample puzzles of varying difficulty.
- **tests/test_sudoku.py**: Unit tests to ensure solving accuracy.

## Performance Comparison
A sample run comparing the solvers on a medium-difficulty puzzle demonstrates a significant performance boost:
- **Baseline Solver**: 4,209 steps
- **CSP Solver (MRV)**: 52 steps
- **Efficiency Improvement**: **98.76%** reduction in search steps.

## Getting Started

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the comparison tool
```bash
python3 main.py --compare
```

### 3. Solve a specific puzzle from the samples
```bash
python3 main.py --file data/samples.txt
```

### 4. Run tests
```bash
PYTHONPATH=. pytest tests/test_sudoku.py
```
