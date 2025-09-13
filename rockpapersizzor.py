"""
WORKFLOW OF PROJECT:
1- Input from user (Rock, paper, scizzor)
2- Computer choice (Computer will choose randomly not conditionally)
3- Result print

Cases:
A- Rock 
Rock - Rock = tie
Rock - Paper = Paper win 
Rock - scizzor = Rock win 

B- Paper 
Paper - Paper = tie
Paper - Rock = Paper win 
Paper - Scizzor = Scizzor win 

C - Scizzor 
Scizzor - Scizzor = tie 
Scizzor - Rock = Rock win 
Scizzor - Paper = Scizzor win

"""

import random
item_list = ["Rock","Paper","Scizzor"]

user_choice = input("Enter your move = Rock,Paper,Scizzor = ")
comp_choice = random.choice(item_list)

print(f"User choice = {user_choice}, Computer choice = {comp_choice}")

if user_choice == comp_choice:
    print("Both choose same: = Match Tie")

elif user_choice == "Rock":
    if comp_choice == "Paper":
        print("Paper covers Rock = Computer")
    else:
        print("Rock smashes Scizzor = You win")

elif user_choice == "Paper":
    if comp_choice == "Scizzor":
        print("Scizzor cuts paper, Computer win")
    else:
        print("Paper covers rock, You win")

elif user_choice == "Scizzor":
    if comp_choice == "Paper":
        print("Scizzor cuts paper, You win")
    else:
        print("Rock smashes scizzor, computer win")  


