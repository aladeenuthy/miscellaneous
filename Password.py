"""
Program to emulate Iphone password program
"""
password = 345
Input = 0
number_of_times = 1
while Input != password:

    Input = int(input("Enter password: "))
    if Input == password:
        print("correct")
        break
    elif Input != password and number_of_times ==5:
        print("Try again in 5 mins")
        break
    print("Try again")
    number_of_times += 1
