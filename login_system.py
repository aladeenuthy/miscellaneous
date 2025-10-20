name = ""
username = ""
password = ""
confirm_password = ""
email = ""
n, pa = "", ""
while True:
    command = input(
        "Sign up? or you already have an account(input s for Sign up , y for already have an account and end"
        " to end program ): ")
    if command.lower() == "s":
        while True:
            name = input("Full name: ")
            username = input("username: ")
            while True:
                password = input("password(8-15 characters): ")
                if len(password) > 15:
                    print("Password is too long, try again")
                elif len(password) < 8:
                    print("Password is too short, try again")
                else:
                    confirm_password = input("confirm password: ")
                    if password == confirm_password:
                        p = True
                        break
                    else:
                        print("password is not equals too confirm password, try again")
            while True:
                email = input("Valid email: ")
                if "@" not in email:
                    print("invalid email, try again")
                else:
                    e = True
                    break
            if p and e:
                print("Account created....")
                break
    elif command.lower() == "y":
        for x in range(5, 0, -1):
            if x != 5:
                print(f"You have {x} tries")
            n = input("Username: ")
            pa = input("password: ")
            if n == username and pa == password:
                print("You are signed in!.....")
                break
            else:
                print("Username or Password is incorrect")
                print("Try again")
    else:
        print("invalid command, try again")
    if n == username and pa == password:
        break
