password = 345
Input = 0
for tries in range(1, 5):
    Input = int(input("Enter password: "))
    if Input == password:
        print("Phone unlocked")
        break
    elif tries == 4:
        continue
    print("Try again")
else:
    print("Try again in 5 mins")