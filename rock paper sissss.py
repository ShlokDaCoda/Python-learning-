import random

play = input("ENTER CHOICE: ")


comp = random.choice(["rock","paper","sci"])

if play != (["rock","paper","sci"]):
    print("wrong choice")

if play == comp:
    print("tie") 

elif play == "rock" and comp == "sci":
    print("you picked rock comp picked sci, YOU WIN")
    
elif play == "sci" and comp == "rock":
    print("you picked sci comp picked rock, YOU LOOSE")

elif play == "rock" and comp == "paper":
    print("you picked rock comp picked paper, YOU LOOSE")
elif play == "paper" and comp == "rock":
    print("you picked paper comp picked rock, YOU WIN")

elif play == "paper" and comp == "sci":
    print("you picked paper comp picked sci, YOU LOOSE")
elif play == "sci" and comp == "paper":
    print("you picked sci comp picked paper, YOU WIN")
