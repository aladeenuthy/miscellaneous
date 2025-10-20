from collections import namedtuple

a = namedtuple("Employee", "name, salary, role")
s = a._make(["Uthman", "444", "senior"])  # first way to access set and access elements in a named tuple
s = a("Uthman Abdulmalik", "$21000", "Senior developer")  # second way

print(s)
