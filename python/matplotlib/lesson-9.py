import matplotlib
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image


# Показ изображений и цветовых сеток


# ------- imshow -------
# imshow — функция matplotlib для отображения изображений и двумерных массивов данных
# - Показывает данные в виде изображения на сетке пикселей
# - Каждый элемент массива соответствует одному пикселю
# - Полезно для визуализации изображений, тепловых карт, матриц
#
# Основные параметры:
# - cmap — цветовая схема (например, 'gray', 'viridis', 'hot', 'coolwarm')
# - interpolation — метод интерполяции между пикселями ('nearest', 'bilinear', 'bicubic')
# - aspect — соотношение сторон ('auto', 'equal')
# - vmin, vmax — минимальное и максимальное значения для цветовой шкалы
# - extent — границы изображения [left, right, bottom, top]
# - origin — положение начала координат ('upper' или 'lower')
# - alpha — прозрачность (от 0 до 1)


# img = Image.open('/home/edgar/Pictures/panda-2.jpg')

# plt.imshow(img)


img = Image.open('/home/edgar/Pictures/linux-logo.png').convert('L')
img = np.array(img)

data = np.random.randint(0,255,(100,100))
x = plt.imshow(img,cmap='winter',origin='lower',aspect='equal',alpha=0.7)
plt.colorbar(x)

plt.show()




