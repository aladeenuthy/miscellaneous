"""
prgram to covert dollar to naira and naira to dollar
"""


def converter(currency_type):
    try:
        if currency_type == "D" or currency_type == "N":
            amount = int(input("Input amount to convert: "))
            if currency_type == "N":
                calc = amount * 367
                return f'You have #{calc}'
            elif currency_type == "D":
                calc = amount / 367
                return f'You have ${calc}'
        else:
            print("Invalid input, run the program to try again")
    except ValueError:
        print("Invalid value, rerun program to try again ")


currency = input("Convert to Naira(N) or Dollar(D): ").upper()
print(converter(currency))
