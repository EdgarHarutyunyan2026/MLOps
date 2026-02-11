import numpy as np
import time


N = 100_000_000  # 100 миллионов элементов

# Создание данных
data_list = list(range(N))
data_np = np.arange(N)

# Суммирование элементов (Python list)
start = time.time()
sum_list = sum(data_list)
end = time.time()
print("Сумма списка Python:", end - start, "секунд")

# Суммирование элементов (NumPy)
start = time.time()
sum_np = np.sum(data_np)
end = time.time()
print("Сумма массива NumPy:", end - start, "секунд")
