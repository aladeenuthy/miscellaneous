import re
text_to_search = """
abcdefghijklmnopqrstuvwxyz

ABCDEFGHIJKLMNOPQRSTUVWXYZ

1234567890
Mr Abdulmalik
Mr Uthman

coreys.com

meta characters (need to be escaped)
. ^ * () {} [] / | + $ ?
123.555.678
charlesamoeba@gmail.com
aladeenuthy21@gmail.com
aladeenuthman@email.com
mohammedowayale@gmail.com
uth-abdulmalik@university.edu
abdul.uthman@my-work.net



"""
sentence = "Begin of a string string 9"
url = """
https://www.google.com
http://mxtrends.ga
https://amazon.com

"""
pattern = re.compile(r'[a-g]')
matches = pattern.finditer(sentence)
for match in matches:
    print(match)