import random
import copy
from dices import rollD4, rollD6, rollD8, rollD12, rollD20, rollD100
 
player_info = {
    
    "name": "",
    "email": "",
    "country": "",
    "wins": 0,
    "rolls": []


}




# Variables to keep track of the score
winning_score = 3
#Array for storing the names of the player:

# Array for storing the number of wins for each player:

gameover = False
round = 0
players = []

#Obtain the number of players:
number_of_players = int(input("How many players? "))

for i in range(number_of_players):
    
    dict_copy = copy.deepcopy(player_info)
    
    name = input(f"What is the name of the Player {i+1}?")
    email = input(f"What is the email of the player {i+1}?")
    country = input(f"What country is the player from {i+1}?")

    dict_copy["name"] = name
    dict_copy["email"] = email
    dict_copy["country"] = country
    players.append(dict_copy)
    

while gameover is False:
  
    # Dice roll for each player in the current rounds:
    current_rolls = []
     

    for i in players:
        roll = rollD6()
        
        i["rolls"].append(roll)
        current_rolls.append(roll)
        print(f"{i['name']} Rolled a {roll}")
    
    input("\nPress ENTER to continue...")

    max_roll = max(current_rolls)
    

    winners = []

    for j in players:
        print(j["rolls"]) 

        if(j["rolls"][-1] == max_roll):

            j["wins"] += 1

            winners.append(j["name"])

    

            




    

    print(f"The winner(s) of this round: {(winners)}")

    for z in players:
        if z["wins"] >= winning_score:
            print(f"\n{z['name']} is the new champion of the game with {z['wins']} wins!")
            gameover = True

    if gameover is False:
        print("This heated battle of Dices is still going on! Who will win in the end?")

    round += 1
    
filename = input("Enter the filename to save the game history: ")
with open(filename, "w") as file:
    for each_player in players:
        
         file.write(
            f"Name: {each_player['name']}\n"
            f"* E-mail: {each_player['email']}\n"
            f"* Country: {each_player['country']}\n"
            f"* Wins: {each_player['wins']}\n\n "

        )
         
    file.write("\nGame rounds:\n")

    for r in range(round):

        rolls_str = ""


        for i, each_player in enumerate(players):
            rolls_str += f"{each_player['name']} rolled {each_player['rolls'][r]}"

            if i < len(players) -1:
                rolls_str += ", "

        file.write(f"Round {r+1}:\n {rolls_str}\n")

print("\nGame over! Results saved successfully.")

    
    


   
        
