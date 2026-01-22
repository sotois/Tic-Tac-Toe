def create_board():
  board = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
  return board
  
def display_board(board):
  for row in board:
    print("{} | {} | {}".format(row[0], row[1], row[2]))
    
def get_player_choice():
  player_choice = input("Player {}, enter a number from 1 to 9:".format("X"))
  return int(player_choice)
  
def place_move(board, player_choice):
  for row in board:
    for i in range(3):
      if row[i] == player_choice:
        row[i] = "X"
        return
        
def check_winner(board):
   winning_combos = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]
   
   for combo in winning_combos:
     if (board[combo[0]] == "X" and
     board[combo[1]] == "X" and
     board[combo[2]] == "X"):
       return True

   return False
