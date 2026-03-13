import numpy as np
import pandas as pd

count_df = pd.read_csv('/home/edgar/DevOps/MLOps/python/pandas/data.csv')

description_numerical = count_df.first_name.describe()
# print(description_numerical)

data = {
    'Name': ['Alice','Bob','Carol','David','Eva'],
    "Age" : [25,30,35,40,45]
}

df = pd.DataFrame(data)

# def add_five(el):
#     return el + 5

# df["NewAge"] = df['Age'].apply(add_five)
# print(df)



average_value = count_df.id.mean()
print(average_value)

def subtract(row):
    row.id = row.id - average_value
    return row


result = count_df.apply(subtract,axis='columns')
# print(result['first_name'].value_counts())
print(result)