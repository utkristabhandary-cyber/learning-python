board = []   
for i in range(9):    
    board.append(" ")

print("alu cross! (Positions 1-9)")

for i in range(9):
 
    print(f"\n {board[0]} | {board[1]} | {board[2]} \n --+---+-- \n {board[3]} | {board[4]} | {board[5]} \n --+---+-- \n {board[6]} | {board[7]} | {board[8]} \n")

    if i % 2 == 0 :
        player = "X" 
    else :
        player = "O"
    
 
    while True:
        try:
            move = int(input(f"Player {player}, enter position: ")) - 1
            if 0 <= move <= 8 and board[move] == " ":
                board[move] = player
                break
            print("Invalid move, try again.")
        except ValueError:
            print("Please enter a number.")
            
    wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    if any(board[a] == board[b] == board[c] == player for a, b, c in wins):
        print(f"\nPlayer {player} wins!")
        print(f" {board[0]} | {board[1]} | {board[2]} \n {board[3]} | {board[4]} | {board[5]} \n {board[6]} | {board[7]} | {board[8]} ")
        break
else:
    print("\nIt's a draw!")