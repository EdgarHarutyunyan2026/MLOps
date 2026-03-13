from sklearn import datasets
from matplotlib import pyplot as plt
from sklearn.linear_model import LogisticRegression 
from sklearn.metrics import accuracy_score , confusion_matrix
import seaborn as sns

X, y = datasets.make_classification(n_samples=20, n_features=2, n_classes=2,n_informative=2, n_redundant=0, random_state=2)

# plt.scatter(X[:,0], X[:,1], c=y)
# plt.xlabel('Feature X')
# plt.ylabel('Feature Y')
# plt.title('Synthetic Classification Dataset')
# plt.show()


logreg = LogisticRegression()
logreg.fit(X, y)
pred = logreg.predict(X)

print(y)
print(pred)

cm = confusion_matrix(y, pred)
# print(cm)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.show()