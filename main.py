import argparse
import sys
from src.sudoku.models import SudokuBoard
from src.sudoku.solvers import BaselineSolver, CSPSolver

def main():
    parser = argparse.ArgumentParser(description="Sudoku CSP Solver")
    parser.add_argument("--puzzle", type=str, help="Sudoku puzzle as a string of 81 characters (0 for empty)")
    parser.add_argument("--file", type=str, help="Path to a file containing a puzzle string")
    parser.add_argument("--compare", action="store_true", help="Compare baseline and CSP solvers")
    
    args = parser.parse_args()

    puzzle_str = None
    if args.file:
        try:
            with open(args.file, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        puzzle_str = line
                        break
        except Exception as e:
            print(f"Error reading file: {e}")
            sys.exit(1)
    
    if not puzzle_str:
        puzzle_str = args.puzzle if args.puzzle else (
            "000000000"
            "000003085"
            "001020000"
            "000507000"
            "004000100"
            "090000000"
            "500000073"
            "002010000"
            "000040009"
        )
    
    try:
        board = SudokuBoard.from_string(puzzle_str)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

    print("Initial Puzzle:")
    print(board)
    print("\n" + "="*40 + "\n")

    if args.compare:
        print("Running Baseline Solver...")
        baseline = BaselineSolver(board)
        if baseline.solve():
            print("Baseline Solved!")
            print(f"Steps: {baseline.steps}")
            print(f"Time: {baseline.solve_time:.4f}s")
        else:
            print("Baseline failed to solve.")
        
        print("\n" + "-"*20 + "\n")

        print("Running CSP Solver (with MRV)...")
        csp = CSPSolver(board)
        if csp.solve():
            print("CSP Solved!")
            print(csp.board)
            print(f"Steps: {csp.steps}")
            print(f"Time: {csp.solve_time:.4f}s")
            
            improvement = (baseline.steps - csp.steps) / baseline.steps * 100 if baseline.steps > 0 else 0
            print(f"\nEfficiency improvement (steps): {improvement:.2f}%")
        else:
            print("CSP failed to solve.")
    else:
        print("Running CSP Solver...")
        csp = CSPSolver(board)
        if csp.solve():
            print("Solved Board:")
            print(csp.board)
            print(f"\nSteps taken: {csp.steps}")
            print(f"Time taken: {csp.solve_time:.4f}s")
        else:
            print("No solution found.")

if __name__ == "__main__":
    main()
