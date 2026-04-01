class SudokuBoard:
    """Stores the 9x9 grid. Handles cell access, updates, and move validation."""

    def __init__(self, grid: list[list[int]]):
        self.grid = [row[:] for row in grid]

    def get_row(self, row: int) -> list[int]:
        return self.grid[row]

    def get_column(self, col: int) -> list[int]:
        return [self.grid[row][col] for row in range(9)]

    def get_subgrid(self, row: int, col: int) -> list[int]:
        start_row = (row // 3) * 3
        start_col = (col // 3) * 3
        values = []
        for r in range(start_row, start_row + 3):
            for c in range(start_col, start_col + 3):
                values.append(self.grid[r][c])
        return values

    def is_valid_move(self, row: int, col: int, num: int) -> bool:
        if num in self.get_row(row):
            return False
        if num in self.get_column(col):
            return False
        if num in self.get_subgrid(row, col):
            return False
        return True

    def set_value(self, row: int, col: int, num: int):
        self.grid[row][col] = num

    def get_value(self, row: int, col: int) -> int:
        return self.grid[row][col]
    def print_board(self):
        print()
        for r in range(9):
            if r > 0 and r % 3 == 0:
                print("-------------------")
            row_str = ""
            for c in range(9):
                if c > 0 and c % 3 == 0:
                    row_str += "| "
                row_str += str(self.grid[r][c]) + " "
            print(row_str.strip())
        print()