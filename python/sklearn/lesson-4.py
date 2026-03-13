import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


import sklearn
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.tree import export_graphviz
from sklearn.metrics import accuracy_score


data = pd.read_csv('./titanic.csv')
# print(data.head())
x = data
x = x.drop(['survived'], axis=1)
y = data['survived']

x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.33, random_state=42)


model_tree = DecisionTreeClassifier(max_depth=4)
model_tree.fit(x_train, y_train)
# print(model_tree.score(x_test, y_test))

# for name, importance in zip(x.columns, model_tree.feature_importances_):
#     print(f"{name}: {importance:.3f}")

export_graphviz(model_tree, out_file='tree.dot', feature_names=x.columns, class_names=['0','1'], filled=True)
y_pred = model_tree.predict(x_test)
print('---------y_pret---------')
print(y_pred)
print('---------y_test---------')
print(y_test.values)
print(accuracy_score(y_test, y_pred))