import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import scale

from pylab import rcParams
rcParams['figure.figsize'] = 10, 6


windows = np.random.randint(10,50,(100,1))
tax = 256 + 100 * windows


# plt.plot(windows, tax, 'rs')
# plt.xlabel('Windows')
# plt.ylabel('Tax')
# plt.show()

x= windows
y = tax

linreg = LinearRegression()
linreg.fit(x,y)
print(linreg.coef_,linreg.intercept_)