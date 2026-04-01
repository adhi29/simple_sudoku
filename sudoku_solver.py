from sudoku_board import SudokuBoard

class SudokuSolver:
    """Solves the board using recursive backtracking and validates the final result."""

    def __init__(self, board: SudokuBoard):
        self.board = board

    def find_empty_cell(self) -> tuple[int, int] | None:
        for r in range(9):
            for c in range(9):
                if self.board.get_value(r, c) == 0:
                    return (r, c)
        return None

    def solve(self) -> bool:
        empty = self.find_empty_cell()
        if empty is None:
            return True

        row, col = empty

        for num in range(1, 10):
            if self.board.is_valid_move(row, col, num):
                self.board.set_value(row, col, num)

                if self.solve():
                    return True

                self.board.set_value(row, col, 0)

        return False

    def is_solution_valid(self) -> bool:
        expected = set(range(1, 10))

        for r in range(9):
            if set(self.board.get_row(r)) != expected:
                return False

        for c in range(9):
            if set(self.board.get_column(c)) != expected:
                return False

        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                if set(self.board.get_subgrid(r, c)) != expected:
                    return False

        return True