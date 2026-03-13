from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
import numpy as np
from matplotlib import pyplot as plt

boston = fetch_openml(name="boston", version=1, as_frame=True)
X = boston.data
y = boston.target

# print(X.describe())
# print(boston['DESCR'])

# X.hist(X.columns, figsize=(10, 10))
# plt.show()    

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.33, random_state=42)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# print(X_train_scaled)
# print(np.std(X_train_scaled, axis=0))

model = LinearRegression()

model.fit(X_train, y_train)
y_train_pred = model.predict(X_train)
y_test_pred  = model.predict(X_test)

plt.figure(figsize=(10, 5))
plt.bar(X.columns, model.coef_)
plt.show()