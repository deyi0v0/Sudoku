from typing import List, Optional, Set, Tuple

class SudokuBoard:
    def __init__(self, grid: List[List[int]]):
        if len(grid) != 9 or any(len(row) != 9 for row in grid):
            raise ValueError("Grid must be 9x9")
        self.grid = [row[:] for row in grid]

    @classmethod
    def from_string(cls, data: str) -> 'SudokuBoard':
        """Parses a string of 81 characters into a Sudoku board."""
        data = data.replace('\n', '').replace(' ', '')
        if len(data) != 81:
            raise ValueError("Input string must be 81 characters long")
        
        grid = []
        for i in range(0, 81, 9):
            row = [int(c) if c.isdigit() else 0 for c in data[i:i+9]]
            grid.append(row)
        return cls(grid)

    def is_valid(self, row: int, col: int, val: int) -> bool:
        # Check row (excluding current cell)
        for c in range(9):
            if c != col and self.grid[row][c] == val:
                return False
        
        # Check column (excluding current cell)
        for r in range(9):
            if r != row and self.grid[r][col] == val:
                return False
        
        # Check 3x3 box (excluding current cell)
        sr, sc = 3 * (row // 3), 3 * (col // 3)
        for r in range(sr, sr + 3):
            for c in range(sc, sc + 3):
                if (r != row or c != col) and self.grid[r][c] == val:
                    return False
        
        return True

    def get_empty_cells(self) -> List[Tuple[int, int]]:
        return [(r, c) for r in range(9) for c in range(9) if self.grid[r][c] == 0]

    def __str__(self) -> str:
        res = []
        for r in range(9):
            if r % 3 == 0 and r != 0:
                res.append("-" * 21)
            row_str = []
            for c in range(9):
                if c % 3 == 0 and c != 0:
                    row_str.append("|")
                row_str.append(str(self.grid[r][c]) if self.grid[r][c] != 0 else ".")
            res.append(" ".join(row_str))
        return "\n".join(res)

    def copy(self) -> 'SudokuBoard':
        return SudokuBoard(self.grid)
