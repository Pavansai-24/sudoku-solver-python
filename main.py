#print the board
def print_board(board):
    for i in range(9):
        if i%3==0 and i!=0:
            print("-"*21)
        for j in range(9):
            if j%3==0 and j!=0:
                print("|",end=" ")
            if board[i][j]==0:
                print(".", end=" ")
            else:
                print(board[i][j],end=" ")
        print()

#find the first empty cell
def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j]==0:
                return (i,j)
    return None

#check validity
def is_valid(board,row,col,num):
    for i in range(9):
        #column validity
        if board[i][col]==num:
            return False
        #row validity
        if board[row][i]==num:
            return False
    #box validity 9*9 grid
    start_i=(row//3)*3
    start_j=(col//3)*3
    for i in range(3):
        for j in range(3):
            if board[start_i+i][start_j+j]==num:
                return False
    return True

#solve
def solve(board):
    """Solve the Sudoku puzzle using backtracking."""
    empty=find_empty(board)
    if empty is None:
        return True
    row,col=empty
    for num in range(1,10):
        if is_valid(board,row,col,num):
            board[row][col]=num
            if solve(board):
                return True
            board[row][col]=0
    return False

#main function
def main():
    #create a board
    board=[]
    print("Enter the sudoku board:")

    #enter elements
    for i in range(9):
        row=list(map(int,input().split()))
        board.append(row)

    print("\nOriginal Sudoku:\n")
    print_board(board)

    if solve(board):
        print("\nSolved Sudoku:\n")
        print_board(board)
    else:
        print("No solution exists.")
if __name__ == "__main__":
    main()
    
            

