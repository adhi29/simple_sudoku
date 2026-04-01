# Python Sudoku Solver using OOPs Concepts

It is of three classes, as mentioned in the assignment

## Class 1: SudokuBoard
**Represents the Sudoku grid.**
### Responsibilities:
• store the board

• print the board

• check the validity of a move

• retrieve row/column/subgrid values

## Class 2: SudokuSolver
 **Responsible for solving the puzzle.** 
### Responsibilities:
• implement the solving algorithm

• fill empty cells

• check solution validity

## Class 3: SudokuGame
**Handles the interaction and execution flow.** 
### Responsibilities:
• load puzzle

• call solver

• display results

**This code solves any Sudoku grid that is of 9X9 format**

**It handles the Sudoku in two ways: either with the existing grid (which is the default in the program) or a new grid, which can be given at run time.**

## LOGIC BEHIND THIS

It uses a backtracking algorithm

### ALGORITHM :

1. Find the next empty cell.
2. Try placing numbers 1–9.
3. If a number is valid, place it and recurse.
4. If recursion fails, backtrack and try the next number.
5. If no number works, return False (triggers backtrack in parent call).
6. If no empty cell remains, the puzzle is solved and returns True.

•It can handle the input only when the numbers are input in the format of (,) between the numbers or numbers seperated by space.


•Empty cell is replaced by zero

•After getting the input it checks every row ,column and subgrid is valid or not and proceeds to solve the empty cells.











       



