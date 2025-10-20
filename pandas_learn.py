import pandas as pd
"""
Making a data frame
"""
dic = {
    "names": ["uthman", "Abdulmalik", "Saeedu", "Kassi"],
    "age": [61, 19, 20, 56],
    "school": ["unilorin", "unilorin", "Fut", "Coe"],
    "course": ["Math", "Comp science", "Waft", "criminology"]
}
f = pd.DataFrame(dic)

"""
Merging two data frames
"""
df1 = pd.DataFrame({"Int_rate": [2, 1, 2, 3], "IND_GDP": [50, 45, 45, 67], "HPI": [80, 85, 70, 40], "extra": [2,2,2,2]},
                   index=[2001, 2002, 2003, 2004])
df2 = pd.DataFrame({"Int_rate": [2, 1, 2, 3], "IND_GDP": [50, 45, 45, 67], "HPI": [80, 85, 70, 40]},
                   index=[2005, 2006, 2007, 2008])
merge = pd.merge(df1, df2,)

"""
Joining two data frames
"""

df3 = pd.DataFrame({ "IND_GDP": [50, 45, 45, 67], "HPI": [80, 85, 70, 40], "extra": [2,2,2,2]},
                   index=[2001, 2002, 2003, 2004])
df4 = pd.DataFrame({ "L": [50, 45, 45, 67], "U": [80, 85, 70, 40]},
                   index=[2002, 2003, 2004, 2005])

joined = df4.join(df3)
print(joined)
"""
concatenating two data frames
"""
concat = pd.concat([df1, df2])
