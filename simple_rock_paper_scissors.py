
w=0
l=0
d=0

import random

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

    if a == 1:
        ai = "r"
        if j == "r":
            print("\nDraw\nAI also choosed Rock\n")
            d+=1
        elif j == "s":
            print("\nYou Lose\nAI choosed Rock\n")
            l+=1
        elif j == "p":
            print("\nYou Won\nAI choosed Rock\n")
            w+=1

    elif a == 2:
        ai = "p"
        if j == "p":
            print("\nDraw\nAI also choosed Paper\n")
            d+=1
        elif j == "r":
            print("\nYou Lose\nAI choosed Paper\n")
            l+=1
        elif j == "s":
            print("\nYou Won\nAI choosed Paper\n")
            w+=1

    elif a == 3:
        ai = "s"
        if j == "s":
            print("\nDraw\nAI also choosed Scissor\n")
            d+=1
        elif j == "p":
            print("\nYou Lose\nAI choosed Scissor\n")
            l+=1
        elif j == "r":
            print("\nYou Won\nAI choosed Scissor\n")
            w+=1

print(f"\nTotel Games Played : {d+l+w}\nTotal Wins : {w},Total Loss : {l},Total Draws : {d}\nThanks For Playing")
