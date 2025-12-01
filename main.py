#Tic-Tac-Toe Game Winner

#Given a board of a tic-tac-toe game,
#find the winner. A sample board is given as follows:

#board = [['O', 'X', 'X'] ,['X', 'X', 'O'],['O', 'X', 'X']]

board = [['O', 'X', 'X'],
         ['X', 'X', 'O'],
         ['O', 'X', 'X']]

def check_winner(board):
    # check rows,columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != '':
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != '':
            return board[0][i]
    # check diagonals
    if board[0][0] == board[1][1] == board[2][2] != '':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != '':
        return board[0][2]
    return "Draw"

winner = check_winner(board)
print("Winner is:", winner)