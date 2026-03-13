from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import numpy as np



rng = np.random.RandomState(42)
x = 10 * rng.rand(50)
y = 2 * x - 1 + rng.randn(50)
# plt.scatter(x, y)
# plt.plot(x, y , 'ro')
# plt.show()

model = LinearRegression(fit_intercept=True)


X = x[:,np.newaxis]
model.fit(X, y)
print(model.coef_, model.intercept_)
y_pred = model.predict(X)
# plt.scatter(x, y)
# plt.plot(x, y_pred, 'r-')
# plt.show()

xfit = np.linspace(-1,11)
Xfit = xfit[:, np.newaxis]
yfit = model.predict(Xfit)

plt.scatter(x, y)
plt.plot(xfit, yfit, 'r-')
plt.show()