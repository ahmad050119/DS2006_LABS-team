import random
from dices import rollD4, rollD6, rollD8, rollD12, rollD20, rollD100
 




# Variables to keep track of the score
winning_score = 3
#Array for storing the names of the player:
player_names = []
# Array for storing the number of wins for each player:
player_wins = []
gameover = False
round = 0
#Obtain the number of players:
number_of_players = int(input("How many players? "))

for i in range(number_of_players):
    name = input(f"What is the name of the Player {i+1}?")
    player_names.append(name)

for i in range(number_of_players):
    player_wins.append(0)

different_dices = [rollD4, rollD6, rollD8, rollD12, rollD20, rollD100]
dice_used_each_round = random.choice(different_dices)

player_rolls_history = []


for i  in range(number_of_players):
    player_rolls_history.append([])
    



while gameover is False:
    different_dices = [rollD4, rollD6, rollD8, rollD12, rollD20, rollD100]
    dice_used_each_round = random.choice(different_dices)
    dice_used_each_round2 = random.choice(different_dices)
    # Dice roll for each player in the current rounds:
    current_rolls = []
    total_rolls_of_player = []
     

    for i in range(number_of_players):
        roll = dice_used_each_round() 
        roll2 = dice_used_each_round2()
        total_roll = roll + roll2
        total_rolls_of_player.append(total_roll)
        current_rolls.append((roll, roll2))
        player_rolls_history[i].append((roll, roll2))
        
        print(f"{player_names[i]} rolled a {roll} and a {roll2} and is in total {roll + roll2}")

    input("\nPress ENTER to continue...")

    max_roll = max(total_rolls_of_player)
    

    winners = []

    for j in range(len(total_rolls_of_player)):
        if total_rolls_of_player[j] == max_roll:
            winners.append(player_names[j])
            player_wins[j] += 1

    print(f"The winner(s) of this round: {(winners)}")

    for z in range(number_of_players):
        if player_wins[z] >= winning_score:
            print(f"\n{player_names[z]} is the new champion of the game with {player_wins[z]} wins!")
            gameover = True

    if gameover is False:
        print("This heated battle of Dices is still going on! Who will win in the end?")

    round += 1
    
filename = input("Enter the filename to save the game history: ")
with open(filename, "w") as file:
    for round_number in range(round):
        # build a per-player string for this round
        per_player = [f"{player_names[i]} rolled {player_rolls_history[i][round_number]}" 
                      for i in range(number_of_players)]
        rolls_str = "; ".join(per_player) + ";"
        # write the header + rolls for this round on one line
        file.write(f"Round {round_number + 1}: {rolls_str}\n")
        print(f"Saving Round {round_number + 1}: {rolls_str}")

    


   
        
