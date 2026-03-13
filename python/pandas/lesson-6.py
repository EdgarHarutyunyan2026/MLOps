import pandas as pd
import matplotlib.pyplot as plt
import numpy
from sklearn.datasets import load_iris  
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

x, y = load_iris(return_X_y=True)

x_train, x_test, y_train, y_test = train_test_split(x,y)

x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.2, random_state=42)


y_pred = [0, 0, 1, 1, 2,]
y_true = [1, 1, 2, 2, 2]
accuracy = accuracy_score(y_true, y_pred)
print(accuracy)