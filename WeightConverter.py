"""
program to convert pounds to kilogram and kilogram to pounds
"""

weight = int(input("Weight: "))  # inputing weight to convert
input_ = input("(L(bs) or (K)g: ")  # choosing type of weight

if input_.upper() == "K":
    calc = weight / 0.45
    print(f'You are {calc} in pounds')
elif input_.upper() == "L":
    calc = weight * 0.45
    print(f'You are {calc} in kilograms')