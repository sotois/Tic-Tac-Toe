def create_board():
  board = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
  return board
  
def display_board(board):
  for row in board:
    print("{} | {} | {}".format(row[0], row[1], row[2]))
    
def get_player_choice(player_symbol):
  player_choice = input("Player {}, enter a number from 1 to 9:".format(player_symbol))
  return int(player_choice)
  
def place_move(board, player_choice, player_symbol):
  for row in board:
    for i in range(3):
      if row[i] == player_choice:
        row[i] = player_symbol
        return
        
def check_winner(board, player_symbol):
   winning_combos = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]
   
   for combo in winning_combos:
     if (board[combo[0]] == player_symbol and
     board[combo[1]] == player_symbol and
     board[combo[2]] == player_symbol):
       return True

   return False
