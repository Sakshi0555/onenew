def is_safe(board,row,col,n):
    for i in range(row):
        if board[i][col]==1:
            return False
    i=row-1
    j=col-1
    while i>=0 and j>=0:
        if board[i][j]==1:
            return False
        i=i-1
        j=j-1
    i=row-1
    j=col+1
    while i>=0 and j<n:
        if board[i][j]==1:
            return False
        i=i-1
        j=j+1
    return True
def solve(row,board,n):
    if row==n:
        return True
    for col in range(n):
        if is_safe(board,row,col,n):
            board[row][col]=1
            if solve(row+1,board,n):
                return True
            board[row][col]=0
    return False
def main():
    n=int(input("Enter NO.Of queens:"))
    board=[[0]*n for i in range(n)]
    if solve(0,board,n):
        for row in board:
            print(*row)
    else:
        print("No solution")
    
    
    
main()
    
    