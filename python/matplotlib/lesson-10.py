import matplotlib
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D


# Как строить трехмерные графики 


# ------- projection='3d' -------
# projection='3d' — параметр для создания трёхмерной системы координат (3D axes)
# - Используется при создании subplot или figure для включения 3D визуализации
# - Позволяет строить графики в трёхмерном пространстве (x, y, z)
# - Требует импорта: from mpl_toolkits.mplot3d import Axes3D

# fig = plt.figure(figsize=(7,4))
# ax_3d = fig.add_subplot( projection='3d')

# x = np.linspace(0,10,50)
# z = np.cos(x)

# ax_3d.set_xlabel('x')
# ax_3d.set_ylabel('y')
# ax_3d.set_zlabel('z')


# ax_3d.plot(x, x, z)

# plt.show()




# ------- meshgrid -------
# meshgrid — функция numpy для создания координатной сетки из одномерных массивов
# - Преобразует два одномерных массива координат в двумерные матрицы
# - Создаёт все возможные комбинации точек (x, y) для построения поверхностей
# - Необходима для построения 3D графиков, контурных карт, поверхностей
#
# Как работает:
# - Принимает два массива: X_vector и Y_vector
# - Возвращает две 2D матрицы: X и Y
# - X содержит значения x, повторяющиеся по строкам
# - Y содержит значения y, повторяющиеся по столбцам
#
# Основные параметры:
# - indexing — порядок индексации ('xy' по умолчанию или 'ij')
# - sparse — создание разреженных массивов (True/False)


# # ----------------------
# x = [1,2,3]
# y = [2,5,6,8]
# xgrid,ygrid = np.meshgrid(x,y)
# print(xgrid)
# print(ygrid)
# # ----------------------

fig = plt.figure(figsize=(7,4))
ax_3d = fig.add_subplot(projection='3d')

x = np.arange(-2*np.pi,2*np.pi,0.2)
y = np.arange(-2*np.pi,2*np.pi,0.2)

xgrid,ygrid = np.meshgrid(x,y)

zgrid = np.sin(xgrid) * np.sin(ygrid) / (xgrid * ygrid)
# ax_3d.plot_wireframe(xgrid,ygrid,zgrid)
ax_3d.scatter(xgrid,ygrid,zgrid, s=1,color='g')
# ax_3d.plot_surface(xgrid,ygrid,zgrid, rstride=5,cstride = 5 , cmap='plasma')



ax_3d.set_xlabel('x')
ax_3d.set_ylabel('y')
ax_3d.set_zlabel('z')

plt.show()