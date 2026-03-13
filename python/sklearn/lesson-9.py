from  sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

iris = load_iris()

# colors = ['red', 'green', 'blue']
# for feature in range(iris.data.shape[1]):
#     plt.subplot(2, 2, feature + 1)
#     for label,color in zip(range(len(iris.target_names)), colors):
#         plt.hist(iris.data[iris.target == label, feature], color=color, label=iris.target_names[label])
#     plt.xlabel(iris.feature_names[feature])
#     plt.legend()
# plt.show()

df_iris = pd.DataFrame(data=iris.data, columns=iris.feature_names)
df_iris['target'] = iris.target

X = df_iris.drop('target', axis=1)
y = df_iris['target']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

sample = pd.DataFrame(
    [[11.1, 13.5, 18.4, 4.2]],
    columns=X_train.columns
)

print(knn.predict(sample))
print(knn.score(X_test, y_test))