def create_board():
  board = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
  return board
  
def display_board():
  board = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
  for row in board:
    print("{} | {} | {}".format(row[0], row[1], row[2]))
