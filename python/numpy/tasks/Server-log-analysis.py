# Парсинг логов nginx и создание массива
import numpy as np



# Читаем файл с логами
with open('/home/edgar/DevOps/MLOps/python/numpy/nginx-logs.txt', 'r') as file:
    logs = file.readlines()

# Создаём массив для хранения данных
requests = []

# Парсим каждую строку лога
for log in logs:
    log = log.strip()  
    if not log:  
        continue
    
    # Разбиваем строку на части
    parts = log.split()
    # Извлекаем последние 3 значения
    status_code = int(parts[-3])
    size_bytes = int(parts[-2])
    time_seconds = float(parts[-1])
    
    # Преобразуем в нужные единицы и создаём массив
    time_ms = int(time_seconds * 1000)  # Переводим в миллисекунды
    size_kb = int(size_bytes / 1024)    # Переводим в килобайты
    
    # Добавляем в массив
    requests.append([time_ms, size_kb, status_code])

print(requests)

# Выводим результат
# print("Создан массив из", len(requests), "запросов:")
# print()
# print("Первые 10 запросов:")
# for i, req in enumerate(requests[:10], 1):
#     print(f"{i}. {req}")

# print()
# print("Последние 5 запросов:")
# for i, req in enumerate(requests[-5:], len(requests)-4):
#     print(f"{i}. {req}")

# print()
# print("Весь массив:")
# print(requests)


# Преобразуем в NumPy массив
requests_array = np.array(requests)

# 1. Среднее время ответа
average_time = np.mean(requests_array[:, 0])
print(f"Среднее время ответа: {average_time:.2f} мс")

# 2. Максимальный размер ответа
max_size = np.max(requests_array[:, 1])
print(f"Максимальный размер ответа: {max_size} кб")

# 3. Процент ошибок (статус >= 400)
statuses = requests_array[:, 2]
errors = np.sum( (statuses >= 400) & (statuses < 500))
total = len(statuses)
error_percent = (errors / total) * 100
print(f"Процент ошибок: {error_percent:.2f}%")







#################

print("---------------------------------------")

# У нас есть requests_array из предыдущего кода

# 1. Топ-5 самых медленных запросов
times = requests_array[:, 0]  # Берём столбец времени
top5_indices = np.argsort(times)[-5:]  # Индексы 5 самых больших времён
top5_slowest = requests_array[top5_indices]  # Получаем сами запросы

print("Топ-5 самых медленных запросов:")
for i, req in enumerate(top5_slowest[::-1], 1):  # Переворачиваем для сортировки от большего
    print(f"{i}. Время: {req[0]} мс, Размер: {req[1]} кб, Статус: {req[2]}")
print()

# 2. Фильтр только успешных запросов (200-299)
statuses = requests_array[:, 2]
successful_mask = (statuses >= 200) & (statuses < 300)  # Маска True/False
successful_requests = requests_array[successful_mask]  # Только успешные

print(f"Успешных запросов: {len(successful_requests)} из {len(requests_array)}")
print()

# 3. Clip - заменить времена > 1000 мс на 1000
times_clipped = np.clip(requests_array[:, 0], 0, 1000)  # Ограничиваем от 0 до 1000
requests_clipped = requests_array.copy()
requests_clipped[:, 0] = times_clipped

print("Времена после clip (max 1000 мс):")
print(f"Было максимальное время: {np.max(requests_array[:, 0])} мс")
print(f"Стало максимальное время: {np.max(requests_clipped[:, 0])} мс")
print()

# 4. Разбить на батчи по 100 и найти среднее для каждого батча
# Если запросов меньше 100, делаем один батч
if len(requests_array) >= 100:
    # Обрезаем до кратного 100
    n_batches = len(requests_array) // 100
    trimmed = requests_array[:n_batches * 100]
    
    # Reshape в батчи по 100
    batches = trimmed.reshape(n_batches, 100, 3)
    
    print(f"Разбили на {n_batches} батча по 100 запросов:")
    for i, batch in enumerate(batches, 1):
        avg_time = np.mean(batch[:, 0])
        print(f"Батч {i}: Среднее время = {avg_time:.2f} мс")
else:
    # Если меньше 100 запросов - считаем среднее для всех
    avg_time = np.mean(requests_array[:, 0])
    print(f"Всего {len(requests_array)} запросов (меньше 100)")
    print(f"Среднее время: {avg_time:.2f} мс")
