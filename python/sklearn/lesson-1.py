from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier
from sklearn import metrics
from sklearn.model_selection import train_test_split

import matplotlib.pyplot as plt

iris = load_iris()

X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,random_state=42)
k_range = range(1, 8)

scores = {}
scores_list = []    
for k in k_range:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, y_train)
    y_pred = knn.predict(X_test)
    scores[k] = metrics.accuracy_score(y_test, y_pred)
    scores_list.append(metrics.accuracy_score(y_test, y_pred)) 

print(scores)


knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X, y)
classes = {0: 'setosa', 1: 'versicolor', 2: 'virginica'}
x_new = [[1.0, 1.6, 3.3, 1.25],
         [5.0, 3.6, 1.4, 0.2],
         [5.5, 2.4, 3.7, 1.0]]

y_predict = knn.predict(x_new)
print(classes[y_predict[0]])
print(classes[y_predict[1]])
print(classes[y_predict[2]])

plt.plot(k_range, scores_list)
plt.xlabel('Value of K for KNN')
plt.ylabel('Testing Accuracy')
plt.show()