import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import NullFormatter, FormatStrFormatter,FuncFormatter,ScalarFormatter,FixedFormatter


# Формат отображения меток у координатных осей


# ------- set_major_formatter -------

# set_major_formatter(<Formatter>) — задаёт формат отображения чисел на основных делениях (major ticks)
# - Локатор определяет, где ставить деления
# - Форматтер определяет, как подписывать эти деления


# ------- NullFormatter -------
# NullFormatter — форматтер, который **не отображает подписи делений**
# - Деления остаются, но цифры на оси не видны
# - Полезно для "чистых" графиков, когда нужны только линии или сетка

# fig = plt.figure(figsize=(7,4))
# ax = fig.add_subplot()
# x = np.arange(-np.pi/2,np.pi,0.1)

# ax.plot(x,np.sin(x))
# ax.xaxis.set_major_formatter(NullFormatter())


# ------- FormatStrFormatter -------
# FormatStrFormatter(fmt) — форматирует подписи делений с помощью строки формата
# - fmt: строка формата, как в Python ("%d", "%.1f", "%.2f", ...)

# fig = plt.figure(figsize=(7,4))
# ax = fig.add_subplot()
# x = np.arange(-np.pi/2,np.pi,0.1)

# ax.plot(x,np.sin(x))
# ax.yaxis.set_major_formatter(FormatStrFormatter('y = %.1f'))


# ------- FuncFormatter -------
# FuncFormatter(func) — позволяет задавать подписи делений с помощью функции
# - func(x, pos) → возвращает строку для подписи
# - x: значение деления, pos: номер деления


# def formatOy(x,pos):
#     return f"[{x}]" if x < 0 else f"({x})"

# fig = plt.figure(figsize=(7,4))
# ax = fig.add_subplot()
# x = np.arange(-np.pi/2,np.pi,0.1)

# ax.plot(x,np.sin(x))
# ax.xaxis.set_major_formatter(FuncFormatter(formatOy))

# ax.grid()
# plt.show()

# ------- ScalarFormatter -------
# ScalarFormatter — форматтер для отображения чисел на оси в обычном числовом виде
# - Используется для форматирования основных делений (major ticks)
# - Может автоматически переключаться в научную нотацию (1e6)
# - Позволяет управлять отображением множителя ×10^n


# fig = plt.figure(figsize=(7,4))
# ax = fig.add_subplot()
# x = np.arange(-np.pi/2,np.pi,0.1)

# ax.plot(x,np.sin(x) * 1e5)

# sf = ScalarFormatter()

# # Указываем диапазон, в котором будет использоваться научная нотация
# # (-3, 3) означает: если число меньше 10^-3 или больше 10^3,
# # будет применяться научная запись
# sf.set_powerlimits((-3,3))

# ax.yaxis.set_major_formatter(sf)

# ax.grid()
# plt.show()


# ------- FixedFormatter -------
# FixedFormatter — форматтер, который **показывает точные подписи для делений оси**
# - Каждое основное деление (major tick) получает подпись, которую вы сами задаёте
# - Подходит, когда нужно использовать нестандартные или текстовые подписи

fig = plt.figure(figsize=(7,4))
ax = fig.add_subplot()
x = np.arange(-np.pi/2,np.pi,0.1)


ax.plot(x,np.sin(x))
ax.xaxis.set_major_formatter(FixedFormatter(['a','b','c','d','e','f','g','h']))

ax.grid()
plt.show()