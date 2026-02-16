import matplotlib
import numpy as np
import matplotlib.pyplot as plt



# Рисуем ступенчатые, стековые, stem и точечные графики

# ------- step -------
# step — функция matplotlib для построения ступенчатого графика
# Параметр where определяет, где происходит скачок:
# - 'pre'  — скачок происходит перед точкой
# - 'post' — скачок происходит после точки
# - 'mid'  — скачок происходит посередине интервала

# fig = plt.figure(figsize=(7,7))
# ax = fig.add_subplot()

# x = np.arange(0,10)
# ax.step(x,x,"o--g",where='pre')
# # ax.step(x,x,"o--g",  x,np.cos(x),'-ro' ,where='mid' )
# ax.grid()

# plt.show()



# ------- stackplot -------
# stackplot — функция matplotlib для построения накопительного (stacked) графика
# - Отображает несколько наборов данных как слои, расположенные друг на друге
# - Показывает вклад каждой категории в общий итог
# - Полезно для анализа структуры и изменения долей во времени
#
# Все значения автоматически суммируются по вертикали,
# поэтому верхняя граница графика показывает общую сумму данных

# fig = plt.figure(figsize=(7,7))
# ax = fig.add_subplot()

# x = np.arange(-2,2,0.1)

# y1 = np.array([-y**2 for y in x]) + 8
# y2 = np.array([-y**2 for y in x]) + 8
# y3 = np.array([-y**2 for y in x]) + 8

# ax.stackplot(x,y1,y2,y3)

# ax.grid()

# plt.show()




# ------- stem -------
# stem — функция matplotlib для построения стержневого графика (stem plot)
# - Отображает данные в виде вертикальных линий (стержней) от базовой линии до точки
# - В конце каждого стержня ставится маркер
# - Используется для дискретных данных (сигналы, выборки, последовательности)
#
# В отличие от plot(), точки не соединяются линией,
# а подчёркивается отдельное значение каждой точки

# fig = plt.figure(figsize=(7,7))
# ax = fig.add_subplot()

# x = np.arange(-np.pi,np.pi,0.3)
# ax.stem(x,np.cos(x),linefmt='-.g',markerfmt='vb',bottom=-0.5)

# ax.grid()

# plt.show()


# ------- scatter -------
# scatter — функция matplotlib для построения точечной диаграммы (scatter plot)
# - Отображает данные в виде отдельных точек на плоскости
# - Используется для анализа зависимости между двумя переменными
# - Не соединяет точки линиями (в отличие от plot)
#
# Позволяет дополнительно настраивать:
# - размер точек (параметр s)
# - цвет точек (параметр c)
# - форму маркера (marker)
# - прозрачность (alpha)


# fig = plt.figure(figsize=(7,7))
# ax = fig.add_subplot()

# x = np.random.normal(0,5,500)
# y = np.random.normal(0,5,500)

# ax.scatter(x,y)
# # ax.scatter(x,y, s=50,c='r',linewidths=1,marker='*',edgecolors='g')


# ax.grid()
# plt.show()