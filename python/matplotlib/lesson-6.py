import matplotlib
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import *


# Добавляем легенду и рисуем геометрические фигуры на графиках 

# ------- legend -------
# legend — метод matplotlib для добавления **легенды (подписей линий или объектов графика)**
# - Показывает, какая линия или маркер соответствует каким данным
# - Можно настраивать расположение, стиль и внешний вид легенды

# fig = plt.figure(figsize=(7,4))
# ax = fig.add_subplot()
# line1, = ax.plot(np.arange(0,5,0.2) , "o--g", label='line 1')
# line2, = ax.plot(np.arange(0,10,0.5), 's-.b', label='line 2')

# ax.legend((line1,line2),['line 1', 'line 2'], bbox_to_anchor=(0.2,0.9),facecolor = '#aaa')
# plt.show()


# --------------------------------


x = np.arange(-2*np.pi, 2*np.pi,0.1)
cos = Line2D(x,np.cos(x))

rect = Rectangle((0,0),2.5,0.5,facecolor='g')

fig = plt.figure(figsize=(7,4))
ax = fig.add_subplot()

ax.add_line(cos)
ax.add_patch(rect)
ax.set(xlim=(-2*np.pi,2*np.pi),ylim=(-1,1))

plt.show()