import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import NullLocator,LinearLocator,MultipleLocator,IndexLocator




# fig = plt.figure(figsize=(7,7))
# ax = fig.add_subplot()
# ax.plot(np.arange(0,7,1),'o--g')

# ax.set_xlim(xmin=-5,xmax=15)
# ax.set_ylim(ymin=-1,ymax=8)

# plt.xlim( 0,7)
# plt.ylim( 0,8)



fig = plt.figure(figsize=(7,7))
ax = fig.add_subplot()
ax.plot(np.arange(0,7,1),'o--g')


ax.grid()

# NullLocator
# ax.xaxis.set_major_locator(NullLocator())

# LinearLocator
# ax.xaxis.set_major_locator(LinearLocator(5))

# MultipleLocator
# ax.xaxis.set_major_locator(MultipleLocator(base=2))
# ax.yaxis.set_major_locator(MultipleLocator(base=3))


# IndexLocator
ax.xaxis.set_major_locator(IndexLocator(base=0.5,offset=1))



plt.show()