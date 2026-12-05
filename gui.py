import tkinter as tk
from tkinter import messagebox
from main import solve
root=tk.Tk()
root.title("sudoku solver")
root.geometry("500x500")
root.resizable(False,False)
cells=[]
'''for i in range(9):
    row=[]
    for j in range(9):
        entry=tk.Entry(root,width=2,font=("Arial",20),justify="center")
        entry.grid(row=i,column=j)
        row.append(entry)
    cells.append(row)'''
for i in range(9):
    row=[]
    if i%3==0 and i!=0:
        pady=(5,1)
    else:
        pady=1
    for j in range(9):
        if j%3==0 and j!=0:
            padx=(5,1)
        else:
            padx=1
        entry=tk.Entry(root,width=2,font=("Arial",18),justify="center")
        entry.grid(row=i,column=j,padx=padx,pady=pady)
        row.append(entry)
    cells.append(row)

sample_board = [
    [5,3,0,0,7,0,0,0,0],
    [6,0,0,1,9,5,0,0,0],
    [0,9,8,0,0,0,0,6,0],
    [8,0,0,0,6,0,0,0,3],
    [4,0,0,8,0,3,0,0,1],
    [7,0,0,0,2,0,0,0,6],
    [0,6,0,0,0,0,2,8,0],
    [0,0,0,4,1,9,0,0,5],
    [0,0,0,0,8,0,0,7,9]
]
    
#solve sudoku
def solve_gui():
    #read the gui
    board=[]
    for i in range(9):
        row=[]
        for j in range(9):
            #input validation
            entry=cells[i][j].get()
            if entry=="":
                row.append(0)
            elif len(entry)==1 and entry>="1" and entry<="9":
                row.append(int(entry))
            else:
                messagebox.showerror("Invalid Input","Please enter only digits from 1 to 9.")
                return
        board.append(row)
    #solve sudoku
    if solve(board):
        for i in range(9):
            for j in range(9):
                cells[i][j].delete(0,tk.END)
                cells[i][j].insert(0,str(board[i][j]))
    #no solution exist
    else:
        messagebox.showerror("No Solution","No solution exists.")


solve_button=tk.Button(root,text="Solve",command=solve_gui)
solve_button.grid(row=0,column=9,padx=15)

#reset sudoku
def reset_board():
    for i in range(9):
        for j in range(9):
            cells[i][j].delete(0,tk.END)
reset_button=tk.Button(root,text="Reset",command=reset_board)
reset_button.grid(row=1,column=9,padx=15)

#new game
def new_game():
    for i in range(9):
        for j in range(9):
            cells[i][j].delete(0,tk.END)
            if sample_board[i][j]!=0:
                cells[i][j].insert(0,str(sample_board[i][j]))
new_game_button = tk.Button(root,text="New Game",command=new_game)
new_game_button.grid(row=2,column=9,padx=15)
root.mainloop()
