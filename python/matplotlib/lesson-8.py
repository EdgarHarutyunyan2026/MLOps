import matplotlib
import numpy as np
import matplotlib.pyplot as plt


# Рисуем гистограммы, столбчатые и круговые диаграммы


# ------- hist -------
# hist — функция matplotlib для построения гистограммы
# - Показывает распределение числовых данных
# - Разбивает данные на интервалы (bins)
# - Высота столбца показывает, сколько значений попало в каждый интервал
# Основные параметры:
# - bins — количество интервалов
# - density=True — нормирует гистограмму (показывает плотность, а не количество)
# - color — цвет столбцов
# - edgecolor — цвет границ столбцов

# fig = plt.figure(figsize=(6,4))
# ax = fig.add_subplot()

# y = np.random.normal(0,3,500)

# ax.hist(y,bins=20, color='skyblue', edgecolor='black')

# ax.grid()
# plt.show()


# ------- bar -------
# bar — функция matplotlib для построения столбчатой диаграммы (bar chart)
# - Каждый столбец показывает значение для определённой категории
# - По оси X обычно располагаются категории, по оси Y — числовые значения
# - Полезно для сравнения величин между категориями
#
# Основные параметры:
# - width — ширина столбца
# - color — цвет столбцов
# - edgecolor — цвет границ столбцов


# fig = plt.figure(figsize=(6,4))
# ax = fig.add_subplot()

# x = [f'H{i}' for i in range(10)]
# y = np.random.randint(-20,20,len(x))

# ax.bar(x,y ,width=0.5,edgecolor='r',color='b',yerr=2,linewidth=1,bottom=10)
# # ax.barh(x,y)


# ax.grid()
# plt.show()


#------------------------------

# fig = plt.figure(figsize=(6,4))
# ax = fig.add_subplot()

# x = np.arange(10)
# y1 = np.random.randint(3,20,len(x))
# y2 = np.random.randint(3,20,len(x))
# w = 0.3

# ax.bar(x - w/2, y1, width=w)
# ax.bar(x + w/2, y2, width=w)


# ax.grid()
# plt.show()


# ------- pie -------
# pie — функция matplotlib для построения круговой диаграммы (pie chart)
# - Показывает доли/проценты от целого в виде секторов круга
# - Каждый сектор представляет долю одной категории в общей сумме
# - Полезно для визуализации процентного соотношения частей



# fig = plt.figure(figsize=(6,4))
# ax = fig.add_subplot()

# vals = [10,40,23,30,7]
# labels = ['Tayota','BMW','Lexus','Audi','Lada']
# exp = (0.5,0.1,0,0,0)
# # ax.pie(vals,labels=labels,autopct='%.2f',explode=exp,shadow=True)
# ax.pie(vals,labels=labels,autopct='%.2f',wedgeprops=dict(width=0.7),shadow=True)


# ax.grid()
# plt.show()