import numpy as np
import pandas as pd

data = {
    "Age" : [25,30,35,40,45],
    'Name': ['Alice','Bob','Carol','David','Eva'],
    'Salary' : [5000,5500,6000,6500,7000]
}

df = pd.DataFrame(data)
# # print(df)
# new_df = df.set_index("Name")
# print(new_df.loc[['Alice','Bob'],'Age'])

print(df.loc[df['Age'] > 30])