from random import shuffle


cup = ["", "", "Ball"]
print("You've only got 3 tries")
for x in range(0, 3):
    inp = int(input("Where is the ball?(cup1(0), cup2(1) or cup3(2): "))
    if cup[inp] != "":
        print("You Win!!")
        break
    elif cup[inp] == "" and x < 2:
        print("Try again")
    shuffle(cup)
else:
    print("Sorry you lose!")
