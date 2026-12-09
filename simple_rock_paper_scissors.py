w=0
l=0
d=0

import random #Imports python built in random module which can pick random numbers b/w give range

j = input("Enter Anything To Start Or 'Stop' To Quit : ").lower()

while j != "stop":
    i = input("\nChoose/Enter Rock[R], Paper[P], Scissor[S]\nOr 'Stop' To Quit : ")
    j = i.lower()

    if j == "stop":
        break

    if j not in ["r", "p", "s"]:
        print("\nInvalid Input! Try Again.\n")
        continue

    a = random.randint(1, 3)

    if a == 1: #If the random number is 1 it means Rock
        if j == "r":
            print("\nDraw\nAI also choosed Rock\n")
            d+=1
        elif j == "s":
            print("\nYou Lose\nAI choosed Rock\n")
            l+=1
        elif j == "p":
            print("\nYou Won\nAI choosed Rock\n")
            w+=1

    elif a == 2: #If the random number is 2 it means Paper
        if j == "p":
            print("\nDraw\nAI also choosed Paper\n")
            d+=1
        elif j == "r":
            print("\nYou Lose\nAI choosed Paper\n")
            l+=1
        elif j == "s":
            print("\nYou Won\nAI choosed Paper\n")
            w+=1

    elif a == 3: #If the random number is 3 it means Scissor
        if j == "s":
            print("\nDraw\nAI also choosed Scissor\n")
            d+=1
        elif j == "p":
            print("\nYou Lose\nAI choosed Scissor\n")
            l+=1
        elif j == "r":
            print("\nYou Won\nAI choosed Scissor\n")
            w+=1

print(f"\nTotal Games Played : {d+l+w}\nTotal Wins : {w}, Total Loss : {l}, Total Draws : {d}\nThanks For Playing")
