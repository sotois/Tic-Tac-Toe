def create_board():
  board = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
  return board
  
def display_board(board):
  board = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
  for row in board:
    print("{} | {} | {}".format(row[0], row[1], row[2]))
    
def get_player_choice(player_symbol):
  player_choice = input("Player {}, enter a number from 1 to 9:".format(player_symbol))
  return int(player_choice)
  
def place_move(board, choice, player_symbol):
  for row in board:
    for i in range(row):
      if row[i] == player_symbol:
        row[i] = player_symbol
        return
