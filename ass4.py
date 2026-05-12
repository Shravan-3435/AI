def print_solution(board, n): 
    for i in range(n): 
        for j in range(n): 
            print("Q" if board[i] == j else ".", end=" ") 
        print() 
    print() 
def solve_n_queens(n): 
    board = [-1] * n   # board[i] = column of queen in row i 
    col = [False] * n 
    diag1 = [False] * (2 * n)      # row + col 
    diag2 = [False] * (2 * n)      # row - col + n 
    def solve(row): 
        if row == n: 
            print_solution(board, n) 
            return True   # one solu on found 
        for c in range(n): 
            if not col[c] and not diag1[row + c] and not diag2[row - c + n]: 
                board[row] = c 
                col[c] = diag1[row + c] = diag2[row - c + n] = True 
                if solve(row + 1): 
                    return True   # stop a er first solu on 
                col[c] = diag1[row + c] = diag2[row - c + n] = False 
        return False 
    if not solve(0): 
        print("No solu on exists") 
n = int(input("Enter value of N: ")) 
solve_n_queens(n)