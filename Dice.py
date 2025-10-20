import random


def roll():
    ran = (random.randint(1, 6), random.randint(1, 6))
    return ran


print(roll())
