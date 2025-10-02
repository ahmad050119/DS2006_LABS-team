# Battle of Dices is going to be an amazing 2 player game, 
# where two players face each other using only their sheer luck! 
# 
# The rules are:
# 
# Each player throws one D6.
# The player with the highest roll wins the round.  
# The first player to win 3 times is the winner.
#
# Our main task today is to implement the code necessary to bring this
# amazing game alive!

import random

print("🎲 Welcome to Battle of Dices! 🎲")

# Variables to keep track of the score:
player1_wins = 0
player2_wins = 0
gameover = False
roundcount = 0
player1_roll_list = []
player2_roll_list = []
while not gameover:
    # Round 1
    
    input("\nPress ENTER to roll the dice...")
    player1_roll = random.randint(1, 6)
    player1_roll_list.append(player1_roll)
    print("Player 1 rolled: ", player1_roll)

    
    player2_roll = random.randint(1, 6)
    player2_roll_list.append(player2_roll)
    print("Player 2 rolled: ", player2_roll)

    # So far so good right? But how to check who got the highest roll?

    if player1_roll > player2_roll:
        
        player1_wins += 1
        print("Player 1 wins this round!")
        print("Because ", player1_roll," is greater than ", player2_roll)
    elif player1_roll == player2_roll:
        print("Amaaazzinng! This round has a tie!")
    else:
        player2_wins = player2_wins + 1
        print("Player 2 wins this round!")
        print("Because ", player2_roll," is greater than ", player1_roll)

    # We can print the game score:
    print("The game score is Player1 ", player1_wins, " vs. ", player2_wins, " Player 2.")

    # Now we need to check if either player won.
    if player1_wins == 3:
        print("Player 1 is the winner and the master of this dice competition ")
    elif player2_wins == 3:
        print("Player 2 won and is just better, sorry to break it down to you ")
    else:
        print("The battle ain't over yet, it's getting intense!!! ")

    roundcount += 1

    if player1_wins >= 3 or player2_wins >= 3:
        gameover = True
        print("You played: ", roundcount, " rounds of six sided dice.")
        print("Final score: Player1 ", player1_wins, " vs. ", player2_wins, " Player 2.")
        print("List of rolls per round: ")
        print("Player 1 rolls: ", player1_roll_list)
        print("Player 2 rolls: ", player2_roll_list)

        filename = input("Enter a filename to save the results:")
        with open(filename, "w") as file:
            for i in range(len(player1_roll_list)):
                file.write(f"Round {i+1}: Player 1 rolled {player1_roll_list[i]}, Player 2 rolled {player2_roll_list[i]}\n")
