from sudoku_board import SudokuBoard
from sudoku_solver import SudokuSolver

class SudokuGame:
    """Handles the full game flow — input, validation, solving, and display."""
    STATIC_PUZZLE = [
        [3, 0, 6, 5, 0, 8, 4, 0, 0],
        [5, 2, 0, 0, 0, 0, 0, 0, 0],
        [0, 8, 7, 0, 0, 0, 0, 3, 1],
        [0, 0, 3, 0, 1, 0, 0, 8, 0],
        [9, 0, 0, 8, 6, 3, 0, 0, 5],
        [0, 5, 0, 0, 9, 0, 6, 0, 0],
        [1, 3, 0, 0, 0, 0, 2, 5, 0],
        [0, 0, 0, 0, 0, 0, 0, 7, 4],
        [0, 0, 5, 2, 0, 6, 3, 0, 0]
    ]
    def load_static_puzzle(self) -> list[list[int]]:
        return self.STATIC_PUZZLE
    def load_dynamic_puzzle(self) -> list[list[int]]:
        print("\nEnter your Sudoku puzzle row by row.")
        print("Use 0 for empty cells. Separate numbers with spaces or commas.")
        print("Example: 5 3 0 0 7 0 0 0 0\n")
        grid = []
        for i in range(9):
            while True:
                try:
                    raw = input(f"  Row {i + 1}: ").strip()
                    raw = raw.replace(",", " ")
                    numbers = list(map(int, raw.split()))

                    if len(numbers) != 9:
                        print(f"Expected 9 numbers, got {len(numbers)}. Try again.")
                        continue

                    if not all(0 <= n <= 9 for n in numbers):
                        print("All numbers must be between 0 and 9. Try again.")
                        continue

                    grid.append(numbers)
                    break

                except ValueError:
                    print("Invalid input. Enter only integers separated by spaces.")

        return grid

    def validate_puzzle(self, grid: list[list[int]]) -> tuple[bool, str]:
        for r in range(9):
            row_vals = [v for v in grid[r] if v != 0]
            if len(row_vals) != len(set(row_vals)):
                return False, f"Duplicate value found in Row {r + 1}."

        for c in range(9):
            col_vals = [grid[r][c] for r in range(9) if grid[r][c] != 0]
            if len(col_vals) != len(set(col_vals)):
                return False, f"Duplicate value found in Column {c + 1}."

        for sr in range(0, 9, 3):
            for sc in range(0, 9, 3):
                subgrid_vals = []
                for r in range(sr, sr + 3):
                    for c in range(sc, sc + 3):
                        if grid[r][c] != 0:
                            subgrid_vals.append(grid[r][c])
                if len(subgrid_vals) != len(set(subgrid_vals)):
                    box = (sr // 3) * 3 + (sc // 3) + 1
                    return False, f"Duplicate value found in Subgrid Box {box}."

        return True, "Puzzle is valid."

    def run(self):
        print("\nChoose input mode:")
        print("  [1] Static  — use the builtin sample puzzle")
        print("  [2] Dynamic — enter your own puzzle")

        while True:
            choice = input("\nEnter 1 or 2: ").strip()
            if choice in ("1", "2"):
                break
            print("  Invalid choice. Enter 1 or 2.")

        if choice == "1":
            print("\nLoading static puzzle")
            grid = self.load_static_puzzle()
        else:
            grid = self.load_dynamic_puzzle()

        is_valid, message = self.validate_puzzle(grid)
        if not is_valid:
            print(f"\n Invalid puzzle: {message}")
            print("Please fix the puzzle and try again.")
            return

        print(f"\n {message}")

        board = SudokuBoard(grid)
        print("\nOriginal Puzzle:")
        board.print_board()

        solver = SudokuSolver(board)
        print("", end="", flush=True)

        solved = solver.solve()

        if not solved:
            print("This puzzle has no solution.")
            return

        if not solver.is_solution_valid():
            print("Solver completed but the solution failed verification.")
            return

        print("Solved Puzzle:")
        board.print_board()