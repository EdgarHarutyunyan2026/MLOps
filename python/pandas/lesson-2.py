import numpy as np
import pandas as pd
import string

letters = list(string.ascii_uppercase[:10])
series = pd.Series(
    range(10),
    index=letters,
    name="Product"
    )

# print(series.loc["I"])
# print(series[series > 5])
# print(series**2)
# print(series.sum())

def increase_by_two(el):
    return el + 2

list = series.apply(increase_by_two)

# print(list)

# ----------

data = {
    'Name' : ['Alice','Bob','Eva','Mike','Lara'],
    'Age'  : [25,30,35,40,45],
    'City' : ['New York','San Francisco','Los Angeles','Chicago','Frace']
}

df = pd.DataFrame(
    data,
    index=['A','B','C','D','E']
    )

# print(df.loc['C'])
# print(df.iloc[0:3])
# print(df.loc['A':'D'])
print(df.iloc[1,1])