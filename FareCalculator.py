age = input("Please your provide your age: ")
tax = 0.13
if int(age) <= 10:
    standard_price = 5.0
    total_tax = tax * standard_price
    total_price = standard_price + total_tax
    print(f'The total price is: ${total_price}')
elif int(age) > 10 and int(age) <=18:
    standard_price = 10.0
    total_tax = tax * standard_price
    total_price = standard_price + total_tax
    print(f'The total price is: ${total_price}')
elif int(age) > 18:
    standard_price = 20.0
    total_tax = tax * standard_price
    total_price = standard_price + total_tax
    print(f'The total price is: ${total_price}')