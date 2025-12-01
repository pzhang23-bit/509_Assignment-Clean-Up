# Tic Tac Toe

## 1. Problem Description
#### This problem requires implementing a Tic-Tac-Toe game in which two players 
#### take turns placing marks (X or O) on a 3x3 grid. The program should:
### The program checks:
#### Horizontal lines (3 rows)
#### Vertical lines (3 columns)
#### Two diagonal lines

#### If one player has 3 identical marks in a line, that player is the winner.
#### If there is no such line, the result is a draw.

## 2. how to run
### Accept user input for each turn
#### Validate moves
#### Detect a win or a draw

#### The game ends when one player aligns three marks horizontally, vertically, or diagonally, or when the board is full.

## 3. Solution / Associate Explanation

### The program stores the board as a nested list:

### Approach
### 1. Loop through each row and column (`i = 0~2`)
   ### If three cells in the same row are equal (`board[i][0] == board[i][1] == board[i][2]`)
   ### Or same column (`board[0][i] == board[1][i] == board[2][i]`)
   ### Return that symbol (`'X'` or `'O'`)

## Check both diagonals:
   ### Left-top to right-bottom → `(0,0), (1,1), (2,2)`
   ### Right-top to left-bottom → `(0,2), (1,1), (2,0)`

## 3. If no winning pattern is found, return `"Draw"`.

### This approach ensures all 8 possible winning cases are checked.

## 4. Sample Input / Output
### Input




