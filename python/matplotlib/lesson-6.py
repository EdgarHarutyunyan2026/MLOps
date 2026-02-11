import matplotlib
import numpy as np
import matplotlib.pyplot as plt

fig = plt.figure(figsize=(7,4))
ax = fig.add_subplot()
ax.plot(np.arange(0,5,0.25),'--o',label = "line 1")
ax.plot(np.arange(0,10,0.5),':s',label = "line 2")

ax.legend(["1","2"])
plt.show()
