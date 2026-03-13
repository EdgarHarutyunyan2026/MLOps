import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import numpy as np


cust_df = pd.read_csv('./Cust_Segmentation.csv')


df = cust_df.drop(['Address'], axis=1)

X = df.values[:, 1:]
X = np.nan_to_num(X)
Clus_dataSet = StandardScaler().fit_transform(X)


clusterNum = 3
k_means = KMeans(init='k-means++', n_clusters=clusterNum, n_init=12)
k_means.fit(X)
labels = k_means.labels_

df["Clus_km"] = labels
df.groupby('Clus_km').mean()
print(df.groupby('Clus_km').mean())


