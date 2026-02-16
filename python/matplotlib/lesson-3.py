import matplotlib
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator,LinearLocator,MultipleLocator,IndexLocator,FixedLocator
import numpy as np


#  Граничные значения осей и локаторы для расположения меток на них

# ------- set -------


# fig = plt.figure(figsize=(7,7))
# ax = fig.add_subplot()
# ax.plot(np.arange(0,7,1),'o--g')

# Метод ax.set() позволяет одним вызовом задавать свойства графика.
# Через set можно задать:
#   - xlim, ylim          → границы осей
#   - xlabel, ylabel      → подписи осей
#   - title               → заголовок графика
#   - и многие другие параметры Axes

# ax.set(xlim=(-5, 15),         # Границы оси X: от -5 до 15
#        ylim=(-1, 8),          # Границы оси Y: от -1 до 8
#        xlabel="X ось",        # Подпись оси X
#        ylabel="Y ось",        # Подпись оси Y
#        title="GRAFIK TITLE")  # Заголовок графика

# ------- set_xlim / set_ylim -------
# Методы ax.set_xlim() и ax.set_ylim() позволяют задавать границы осей отдельно.

# ax.set_xlim( xmin=-5,xmax=7 )
# ax.set_ylim( -3,9 )


# ------- plt.xlim / plt.ylim -------
# Функции pyplot (plt.xlim и plt.ylim) делают то же самое, но работают с "текущим" графиком:

# plt.xlim( xmin=-5,xmax=7 )
# plt.ylim(-3,8)


# ------- set_major_locator -------

# set_major_locator позволяет управлять **основными делениями оси**:
#   - указываем локатор, который решает, где будут цифры на оси
#   - можно полностью убрать деления (NullLocator)
#   - можно задать деления через фиксированный шаг (MultipleLocator)
#   - можно оставить автоматический выбор (AutoLocator)

# ------- NullLocator -------

# NullLocator — это локатор оси, который не ставит деления (ticks) вообще.
# Используется, если нужно скрыть метки оси, но оставить сетку или сам график.


fig = plt.figure(figsize=(7,7))
ax = fig.add_subplot()
ax.plot(np.arange(0,10,1),'o--g')

# ax.grid()
# ax.xaxis.set_major_locator(NullLocator())


# ------- LinearLocator -------
# LinearLocator(n) ставит ровно n основных делений на ось

# ax.grid()
# ax.yaxis.set_major_locator(LinearLocator(5))

# ------- MultipleLocator -------
# MultipleLocator(step) ставит основные деления через фиксированный шаг

# ax.grid()
# ax.xaxis.set_major_locator(MultipleLocator(1.7))

# ------- IndexLocator -------
# IndexLocator(base, offset) — ставит деления через каждый 'base' элемент,
# начиная с 'offset'.

# ax.grid()
# ax.xaxis.set_major_locator(IndexLocator(base=1.5,offset=3))

# ------- FixedLocator -------
# FixedLocator(list_of_positions) — ставит деления строго в указанных позициях
# - list_of_positions: список координат, где должны быть деления

# ax.grid()
# ax.xaxis.set_major_locator(FixedLocator([1,1.3,1.7,3,7]))


# ------- set_minor_locator -------

# set_minor_locator(<Locator>) — задаёт локатор для **дополнительных (minor) делений** оси
# - Основные деления задаются через set_major_locator()
# - Дополнительные деления (minor ticks) делают график более точным
# - С помощью minor ticks удобно рисовать сетку между основными делениями



# ------- minorticks_on -------
# minorticks_on — метод оси (Axis) в matplotlib для включения **второстепенных делений** (minor ticks)
# - Основные деления (major ticks) показывают крупные шаги оси
# - Второстепенные деления (minor ticks) показывают промежуточные шаги между основными

ax.minorticks_on()
ax.grid(which='major',lw=2)
ax.grid(which='minor',lw=1)

ax.xaxis.set_minor_locator(NullLocator())

plt.show()