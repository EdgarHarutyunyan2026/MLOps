import matplotlib
import numpy as np
import matplotlib.pyplot as plt

# Логарифмический масштаб у координатных осей

# ------- semilogy / x -------
# semilogy — функция matplotlib для построения графика с логарифмической шкалой по оси Y
# - Ось X остаётся линейной, ось Y отображается в логарифмическом масштабе
# - Полезно, когда значения Y сильно различаются или растут экспоненциально
# - Данные при этом НЕ меняются, меняется только масштаб оси Y

# fig = plt.figure(figsize=(7,4))
# ax = fig.add_subplot()

# x = np.arange(-10*np.pi , 10*np.pi , 0.5)
# ax.plot(x,np.sinc(x) * np.exp(-np.abs(x/10)))
# # ax.semilogy(x,np.sinc(x) * np.exp(-np.abs(x/10)))

# ax.grid()
# plt.show()


# ------- set_yscale -------
# set_yscale — метод оси (Axis) в matplotlib для установки масштаба оси Y
# - Позволяет выбрать тип шкалы для оси Y: 'linear' (линейная), 'log' (логарифмическая), 'symlog' (симметричная логарифмическая) и др.
# - Меняет только отображение оси, данные графика остаются неизменными


# fig = plt.figure(figsize=(7,4))
# ax = fig.add_subplot()

# x = np.arange(-10*np.pi , 10*np.pi , 0.1)
# ax.plot(x,np.sinc(x) * np.exp(-np.abs(x/10)))
# # ax.set_yscale('log',base = 10,subs=[2,5,7] )
# # ax.set_xscale('log')

# ax.set_xscale('symlog',linthresh=2)

# ax.grid()
# plt.show()



# ------- loglog -------
# ax.loglog — метод matplotlib для построения графика с логарифмическими шкалами по обеим осям (X и Y)
# - Ось X и ось Y отображаются в логарифмическом масштабе

# fig = plt.figure(figsize=(7,4))
# ax = fig.add_subplot()

# x = np.arange(-10*np.pi , 10*np.pi , 0.1)
# ax.loglog(x,np.sinc(x) * np.exp(-np.abs(x/10)))

# ax.grid()
# plt.show()