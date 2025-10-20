from random import choice, randint, sample
"""
Password Generator
"""
lower_case = "abcdefghijklmnopqrstuvwxyz"
upper_case = "abcdefghijklmnopqrstuvwxyz".upper()
numbers = "0123456789"
symbols = "@#$%^&*+?"


def password_generator():
    try:
        length = int(input("How long should your password be(6-15)? "))
        want_lower = input("Do you want lower case letters(Y for yes, N for no) ").upper()
        want_upper = input("Do you want upper case letters(Y for yes, N for no) ").upper()
        want_number = input("Do you want numbers(Y for yes, N for no) ").upper()
        want_symbols = input("Do you want symbols(Y for yes, N for no) ").upper()
        res = ""
        if want_upper == "Y" and want_lower == "Y" and want_number == "Y" and want_symbols == "Y":
            combined = choice(lower_case) + choice(upper_case) + choice(numbers) + choice(symbols)
            res = combined + "".join(sample(lower_case + upper_case + symbols + numbers, length - 4))
            return res
        if want_upper == "Y" and want_lower == "Y" and want_number == "Y":
            return three(upper_case, lower_case, numbers, length)
        if want_lower == "Y" and want_symbols == "Y" and want_number == "Y":
            return three(lower_case, symbols, numbers, length)
        if want_upper == "Y" and want_symbols == "Y" and want_number == "Y":
            return three(upper_case, symbols, numbers, length)
        if want_upper == "Y" and want_lower == "Y" and want_symbols == "Y":
            return three(upper_case, symbols, lower_case, length)
        if want_lower == "Y" and want_upper == "Y":
            return two(lower_case, upper_case, length)
        if want_lower == "Y" and want_symbols == "Y":
            return two(lower_case, symbols, length)
        if want_lower == "Y" and want_number == "Y":
            return two(lower_case, numbers, length)
        if want_upper == "Y" and want_symbols == "Y":
            return two(upper_case, symbols, length)
        if want_upper == "Y" and want_number == "Y":
            return two(upper_case, numbers, length)
        if want_number == "Y" and want_symbols == "Y":
            return two(numbers, symbols, length)
        if want_lower == "Y":
            return "".join(sample(lower_case, length))
        if want_upper == "Y":
            return "".join(sample(upper_case, length))
        if want_number == "Y":
            for x in range(length):
                res += str(randint(0, length))
            return res
        if want_symbols == "Y":
            for x in range(length):
                res += choice(symbols)
            return res
    except ValueError:
        return "You've punched in a wrong value input an integer, rerun program to try again"


def three(first, second, third, length):
    return choice(first) + choice(second) + choice(third) + "".join(sample(first + second + third, length - 3))


def two(first, second, length):
    res = choice(first) + choice(second)
    return res + "".join(sample(first + second, length-2))


print(password_generator())