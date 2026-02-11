import matplotlib
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import NullFormatter, FormatStrFormatter,FuncFormatter,ScalarFormatter


# def formatoy(x,pos):
#     return f"[{x}]" if x < 0 else f"({x})" 


fig = plt.figure(figsize=(7,4))
ax = fig.add_subplot()
x = np.arange(-np.pi/2,np.pi,0.1)

ax.plot(x,np.sin(x) * 1e5)

# ax.set_xticklabels([1,-1])
# ax.set_yticklabels([])

# ax.xaxis.set_major_formatter(NullFormatter())
# ax.yaxis.set_major_formatter(FormatStrFormatter("y = %.3f"))
# ax.yaxis.set_major_formatter(FuncFormatter(formatoy))

# ax.yaxis.set_major_formatter(ScalarFormatter)


ax.grid()
plt.show()
