import time         
import matplotlib
import numpy as np
import matplotlib.pyplot as plt


# Создаем анимацию графиков Классы FuncAnimation и ArtistAnimation 

x = np.arange(-2*np.pi,2*np.pi,0.1)

plt.ion()
for deley in np.arange(0,np.pi,0.1):
    y = np.cos(x+deley)

    plt.clf()
    plt.plot(x,y)

    plt.draw()
    plt.gcf().canvas.flush_events()

    time.sleep(0.02)
plt.ioff()
plt.show()