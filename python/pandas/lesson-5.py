import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


df = pd.DataFrame(
    {
        'Country' : ['Kazaxstan','Russia','Belarus','Ukraine','Kazaxstan'],
        'population' : [17.04, 143.5, 9.5, 45.5, 232.12],
        'squre' : [2468454, 6788667, 4878518, 7658544, 4588448]
    }, index=['KZ', 'RU', 'BY', 'UA', 'KZ']
)

lower_country = df.Country.apply(lambda x : x.lower())
# print(lower_country)
 
# print(df.loc['KZ'])
# print(df.iloc[1])
df.plot.hist()

plt.show()