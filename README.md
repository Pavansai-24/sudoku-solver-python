# Sudoku Solver | Python & Tkinter

A Sudoku Solver application built using Python, Tkinter, and the Backtracking Algorithm.

## About the Project

This project provides a graphical interface where users can enter Sudoku values and automatically solve the puzzle using a backtracking algorithm.

## Features

- Interactive 9×9 Sudoku grid.
- Enter Sudoku values manually.
- Automatically solve puzzles using backtracking.
- Reset the board.
- Load a sample Sudoku puzzle using New Game.
- Basic input validation.

## Technologies Used

- Python
- Tkinter
- Backtracking Algorithm

## Project Structure

```text
sudoku-solver-python/
│
├── main.py
├── gui.py
├── README.md
├── invalid sudoku.png
├── sudoku board.png
├── sudoku game.png
└── sudoku solver.png
```

## How to Run

1. Install Python 3 if it is not already installed.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run the GUI application:

```bash
python gui.py
```

*Note: Tkinter is included with most standard Python installations.*

## Application Screenshots

### 1. Sudoku Game Interface

![Sudoku Game](sudoku%20game.png)

### 2. Sudoku Board

![Sudoku Board](sudoku%20board.png)

### 3. Sudoku Solver

![Sudoku Solver](sudoku%20solver.png)

### 4. Invalid Input Handling

![Invalid Sudoku Input](invalid%20sudoku.png)

## Algorithm

The project uses the Backtracking Algorithm:

1. Find an empty cell in the Sudoku grid.
2. Try numbers from 1 to 9.
3. Check whether the number is valid in its row, column, and 3×3 box.
4. If valid, place the number and recursively solve the remaining puzzle.
5. If no number works, backtrack and try another number.

## Author

**Pavan Sai Kolnati**

GitHub: https://github.com/Pavansai-24
