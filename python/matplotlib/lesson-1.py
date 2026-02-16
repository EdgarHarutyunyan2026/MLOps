import numpy as np
import matplotlib
# Указываем backend TkAgg, чтобы график открывался в отдельном окне
# Требует установленный tkinter (python3-tk)
matplotlib.use('TkAgg') 

import matplotlib.pyplot as plt

# ------- plot() -------


# plt.plot() — СОЗДАЁТ линию на графике
# x — ось X
# y — ось Y
# 'r--' :
#   r  → red (красный цвет)
#   -- → пунктирная линия
#
# Возвращает СПИСОК объектов Line2D


# x = np.array([4, 5, 2, 7])
# y = np.array([1, 5, 3, 8 ])
# plt.plot(x,y,'g--')


# ------- grid() -------

# plt.grid() включить сетку
# plt.grid(False) - выключить
# plt.grid()

# plt.show()


# ------- setp() -------

# plt.setp позволяет изменять свойства объектов matplotlib после их создания
# В данном случае мы меняем
# linestyle       = "--",       стиль линии:
# color           = "green",    цвет линии:
# marker          = "s",        маркер
# markerfacecolor = "w",        цвет заливки маркера
# linewidth       =  5          толщина линии


# y = np.arange(0,5,1)
# x = np.array([a*a for a in y])

# x1 = np.arange(5,15,2)
# y1 = np.arange(1,10,2)

# lines = plt.plot(x,y, "o--b" , x1 ,y1 ,"s-.r")
# plt.setp(lines[1], linestyle = "--", color='green' , marker = 's', markerfacecolor = 'w' , linewidth = 5    )

# plt.show()

# ------- fill_between() -------

# plt.fill_between() заливает область между линией

# x = np.arange(-2*np.pi, 2*np.pi, 0.1)
# y = np.cos(x)

# plt.plot(x,y)
# plt.fill_between(x,y)
# plt.fill_between(x,y,where=(y > 0), color = 'r' , alpha=1)
# plt.fill_between(x,y,where=(x < 0), color = 'r' , alpha=0.5)

# plt.grid()
# plt.show()