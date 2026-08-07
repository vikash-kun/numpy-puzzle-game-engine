import numpy as np 

def create_board():
    board = np.full((3, 3), " ")
    return board
def display_board(board):
    for i in range(len(board)):
         print(" | ".join(board[i]))
         if i < len(board) - 1:
          print("-"*9)