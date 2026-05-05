import time
from abc import ABC, abstractmethod
from typing import List, Optional, Tuple, Set
from .models import SudokuBoard

class SudokuSolver(ABC):
    def __init__(self, board: SudokuBoard):
        self.board = board.copy()
        self.steps = 0
        self.solve_time = 0.0

    @abstractmethod
    def solve(self) -> bool:
        pass

class BaselineSolver(SudokuSolver):
    """A brute-force backtracking solver."""
    def solve(self) -> bool:
        start_time = time.time()
        result = self._backtrack()
        self.solve_time = time.time() - start_time
        return result

    def _backtrack(self) -> bool:
        self.steps += 1
        empty = self.board.get_empty_cells()
        if not empty:
            return True
        
        row, col = empty[0]
        for val in range(1, 10):
            if self.board.is_valid(row, col, val):
                self.board.grid[row][col] = val
                if self._backtrack():
                    return True
                self.board.grid[row][col] = 0
        
        return False

class CSPSolver(SudokuSolver):
    """A backtracking solver with MRV heuristic."""
    def solve(self) -> bool:
        start_time = time.time()
        result = self._backtrack()
        self.solve_time = time.time() - start_time
        return result

    def _get_possible_values(self, row: int, col: int) -> Set[int]:
        values = set(range(1, 10))
        
        # Row constraints
        values -= set(self.board.grid[row])
        
        # Column constraints
        for r in range(9):
            if self.board.grid[r][col] in values:
                values.remove(self.board.grid[r][col])
        
        # Square constraints
        sr, sc = 3 * (row // 3), 3 * (col // 3)
        for r in range(sr, sr + 3):
            for c in range(sc, sc + 3):
                if self.board.grid[r][c] in values:
                    values.remove(self.board.grid[r][c])
        
        return values

    def _get_mrv_cell(self) -> Optional[Tuple[int, int]]:
        """Finds the empty cell with the Minimum Remaining Values (MRV)."""
        empty_cells = self.board.get_empty_cells()
        if not empty_cells:
            return None
        
        best_cell = None
        min_remaining = 10
        
        for r, c in empty_cells:
            possible = self._get_possible_values(r, c)
            if len(possible) < min_remaining:
                min_remaining = len(possible)
                best_cell = (r, c)
                if min_remaining == 0: # Early pruning
                    break
        
        return best_cell

    def _backtrack(self) -> bool:
        self.steps += 1
        cell = self._get_mrv_cell()
        
        if cell is None:
            return True
        
        row, col = cell
        possible_values = self._get_possible_values(row, col)
        
        if not possible_values:
            return False
            
        for val in sorted(list(possible_values)):
            self.board.grid[row][col] = val
            if self._backtrack():
                return True
            self.board.grid[row][col] = 0
            
        return False
