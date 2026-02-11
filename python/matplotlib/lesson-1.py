import numpy as np
import matplotlib
# Указываем backend TkAgg, чтобы график открывался в отдельном окне
# Требует установленный tkinter (python3-tk)
matplotlib.use('TkAgg') 

import matplotlib.pyplot as plt


# x = np.array([1, 1, 5, 5, 1])
# y = np.array([1, 5, 5, 1, 1])


y = np.arange(0,5,1)
x = np.array([a*a for a in y])

y2 = [0,1,2,3]
x2 = [i+1 for i in y2]



# plt.plot() — СОЗДАЁТ линию на графике
# x — ось X
# y — ось Y
# 'r--' :
#   r  → red (красный цвет)
#   -- → пунктирная линия
#
# Возвращает СПИСОК объектов Line2D
lines = plt.plot(x,y,'r--')
plt.plot(x2,y2,'m:s')
# plt.plot(x,y, "--")
# plt.plot(x2,y2,"-.")

# plt.setp() — МЕНЯЕТ СВОЙСТВА уже созданного объекта
# НЕ рисует, а только настраивает
#
# lines[0] — первый объект Line2D из списка, который вернул plt.plot()
plt.setp(lines[0],linestyle="--" , marker = 's', markerfacecolor = 'b', linewidth = 4)



plt.grid()
plt.show()
