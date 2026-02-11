import matplotlib
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np


# plt.subplot() —
# 1) СОЗДАЁТ подграфик (Axes)

# ax1 = plt.subplot(2,3,1)
# plt.plot(np.random.random(10))


# ax2 = plt.subplot(2,3,2)
# plt.plot(np.random.random(10))

# ax3 = plt.subplot(2,3,3)
# plt.plot(np.random.random(10))

# ax4 = plt.subplot(2,1,2)
# plt.plot(np.random.random(10))

# ax1.grid()
# ax2.grid()
# ax3.grid()
# ax4.grid()


# fig = plt.figure(figsize=(7,7))
# ax1 = fig.add_subplot(1,3,1)
# ax1.plot(np.arange(0,5,0.1))

# f , ax =plt.subplots(2,5)

# f.set_size_inches(7,7)
# f.set_facecolor('c')

# ax[0,2].plot(np.arange(0,10,0.5))
# ax[1,3].plot(np.arange(0,5,0.5))
# ax[0,2].grid()

# width_ratios — относительная ширина колонок
ws = [1,2,5]
# width_ratios — относительная ширина колонок
hs = [2,0.5]

# Создаём  figure размером 7x4 дюйма
fig = plt.figure(figsize=(7,4))

gs = GridSpec(
    ncols=3,              # Количество колонок
    nrows=2,              # Количество строк
    figure=fig,           # К какой figure привязана сетка
    width_ratios=ws,      # Пропорции ширины колонок
    height_ratios=hs      # Пропорции высоты строк
)

# gs[0,0] → строка 0, колонка 0 (левая верхняя ячейка)
ax1 = plt.subplot(gs[0,0,])
# Строим график на первом подграфике
ax1.plot(np.arange(0,5,0.2))

# gs[1, 0:2] →
#   строка 1 (нижняя)
#   колонки 0 и 1 (растягивается на две колонки)
ax2 = fig.add_subplot(gs[1,0:2])
# Случайные данные
ax2.plot(np.random.random(10))

# gs[:,2] →
#   все строки
#   колонка 2 (третья колонка)
# Подграфик занимает всю правую часть по высоте
ax3 = plt.subplot(gs[:, 2])    
ax3.plot(np.random.random(10))

plt.show()