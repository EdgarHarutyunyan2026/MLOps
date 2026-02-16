import matplotlib
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np


# отображение нескольких координатних осей

# ------ subplot() --------

# СОЗДАЁТ подграфик (Axes)
# nrows — количество строк подграфиков (по вертикали).
# ncols — количество столбцов подграфиков (по горизонтали).
# index — номер текущего подграфика (считается слева направо, сверху вниз, начиная с 1).

# Первый подграфик: верхний ряд, первый столбец
# ax1 = plt.subplot(2,3,1)
# plt.plot(np.random.random(10))

# Второй подграфик: верхний ряд, второй столбец
# ax2 = plt.subplot(2,3,2)
# plt.plot(np.random.random(10))

# Третий подграфик: верхний ряд, третий столбец
# ax3 = plt.subplot(2,3,3)
# plt.plot(np.random.random(10))

# Четвёртый подграфик: второй ряд, второй столбец
# ax4 = plt.subplot(2,3,5)
# plt.plot(np.random.random(10))

# ax1.grid()
# ax2.grid()
# ax3.grid()
# ax4.grid()


# ------ subplots() --------

# # plt.subplots()  создавать сразу несколько подграфиков (axes)  в одной фигуре (figure)
# #  и удобно управлять ими.


# figure, ax = plt.subplots(2,2)


# ------ set_size_inches() ------

# Задаёт размер фигуры в дюймах (ширина × высота)

# figure.set_size_inches(7,7)


# ------ set_facecolor() --------

# # set_facecolor("g")
# # Задаёт цвет фона всей фигуры

# figure.set_facecolor("g")


# ax[0,0].plot(np.arange(0,10,2))
# ax[0,1].plot(np.random.random(5))
# ax[1,0].plot(np.random.random(5))
# ax[1,1].plot(np.random.random(5))

# ax[0,1].grid()
# plt.show()



# ------ figure() --------

# # figure() — создаёт объект Figure.
# # Figure — это всё окно (или "холст"), на котором будут размещаться графики.
# fig = plt.figure(figsize=(7,7))

# ------ add_subplot() --------

# # add_subplot(nrows, ncols, index)
# #  — создаёт и добавляет область для графика (Axes) внутрь Figure.

# ax1 = fig.add_subplot(1,3,3)
# ax1.plot(np.random.random(5))

# ax2 = fig.add_subplot(1,3,1)
# ax2.plot(np.random.random(8))


# plt.show()


# -------- GridSpec -------


# # 1-я колонка → 1/8 всей ширины
# # 2-я колонка → 2/8 всей ширины
# # 3-я колонка → 5/8 всей ширины
# ws = [1,2,5] 

# # Первая строка: 2 / 3 
# # Вторая строка: 1 / 3 
# hs = [2,1] 

# # Создаём  figure размером 7x4 дюйма
# fig = plt.figure(figsize=(7,4))

# gs = GridSpec(
#     ncols=3,              # Количество колонок
#     nrows=2,              # Количество строк
#     figure=fig,           # К какой figure привязана сетка
#     width_ratios=ws,      # ширины колонок  # 1 + 2 + 5 = 8 частей
#     height_ratios=hs      # высоты строк
# )

# # gs[0,0] → строка 0, колонка 0 (левая верхняя ячейка)

# ax1 = plt.subplot(gs[0,0,])
# ax1.plot(np.arange(0,5,0.2))

# # gs[1, 0:2] →
# #   строка 1 (нижняя)
# #   колонки 0 и 1 (растягивается на две колонки)

# ax2 = fig.add_subplot(gs[1,0:2])
# ax2.plot(np.random.random(10))

# # gs[:,2] →
# #   все строки
# #   колонка 2 (третья колонка)
# # Подграфик занимает всю правую часть по высоте

# ax3 = plt.subplot(gs[:, 2])    
# ax3.plot(np.random.random(10))


# plt.show()