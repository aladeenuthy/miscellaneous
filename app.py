price = 24.95
total = 0
discount = price * 40/100
price_after_discount = price - discount
for x in range(1, 61):
    ship_cost = 0
    if x == 1:
        ship_cost = 3
        total = price_after_discount + ship_cost
    elif x > 1:
        ship_cost = 0.75
        total = total + price_after_discount + ship_cost
else:
    print(f'The total price is ${total}') # total cost of all of the goods bought after discount

