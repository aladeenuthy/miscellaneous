import random


number_of_tries = 0
while True:
    if number_of_tries == 9:
        print('This is your last trial!!')
    try:
        val = int(input("Guess a number from 0-10(You get only 10 tries): "))
        answer = random.randint(0, 10)
        if val == answer:
            print(" You won")
            break
        elif val != answer and number_of_tries < 9:
            print("Try again")
        elif val != answer and number_of_tries == 9:
            print("You have used up your trials")
            break
        print(answer)
        number_of_tries += 1
    except ValueError:
        print("Invalid value")
        print("Try again")