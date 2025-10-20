income = input("Please provide your monthly income : ")
tax = 0.13 * int(income)
income_after_tax = int(income) - tax
print(f'Customers income: #{income}')
print(f'Customers tax: #{tax}  ')
print(f'Custumers income after tax: #{income_after_tax}')