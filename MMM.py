"""
Program to calculate mean, median and mode
"""

numbers = [4,3,3,3,5,6,6,6,6,1,2,7,5,10,4]
mean = 0
for element in numbers:
    mean = mean + element  # Adding up the numbers
else:
    print(f'The mean :{mean/len(numbers)}')  # formula for mean
numbers.sort()  # sorting the elements in numbers
print(numbers)
position = (len(numbers) + 1) // 2  # formula for finding position of median
median = 0
if len(numbers) % 2 == 0:  # checking if median is in a even number position
    median = (numbers[position-1] + numbers[position]) / 2  # pulling out element from position
else:
    median = numbers[position-1]
print(f'The median position : {position}th position ')
print(f'The median is : {median}')
mode = 0
for number in numbers:
    if numbers.count(number) > mode:
        mode = number  # finding the modal number in the list
else:
    print(f'The mode: {mode}')

