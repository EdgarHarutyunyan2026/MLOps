from sklearn.datasets import make_regression
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

x, y = make_regression(n_samples=50, n_features=4, noise=10, random_state=42)


model = LinearRegression()
model.fit(x, y)

# print(model.coef_)
# print(model.intercept_)
print(y)
print('-----------------------')
print(model.predict(x))