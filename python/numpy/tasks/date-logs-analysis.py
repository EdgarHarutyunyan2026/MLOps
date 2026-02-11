# Парсинг логов nginx и создание массива
import numpy as np
from datetime import datetime

# Читаем файл с логами
with open('/home/edgar/DevOps/MLOps/python/numpy/nginx-logs.txt', 'r') as file:
    logs = file.readlines()

# Создаём массив для хранения данных
requests = []
dates = []  # Отдельный список для дат

# Парсим каждую строку лога
for log in logs:
    log = log.strip()  
    if not log:  
        continue
    
    # Разбиваем строку на части
    parts = log.split()

    # Извлекаем дату из лога
    # Формат: [11/Feb/2026:08:15:23]
    date_str = parts[3][1:-1]  # Убираем первую скобку [
    # print(date_str)
    
    # Парсим дату
    dt = datetime.strptime(date_str, "%d/%b/%Y:%H:%M:%S")
    
    # Извлекаем последние 3 значения
    status_code = int(parts[-3])
    size_bytes = int(parts[-2])
    time_seconds = float(parts[-1])
    
    # Преобразуем в нужные единицы
    time_ms = int(time_seconds * 1000)
    size_kb = int(size_bytes / 1024)
    
    # Добавляем в массив
    requests.append([time_ms, size_kb, status_code])
    dates.append(dt)

# print("------------requests--------------")
# print(requests )
# print("-----------dates-------------")
# print(dates)
# Преобразуем в NumPy массив
requests_array = np.array(requests)
dates_array = np.array(dates)

print(f"Создан массив из {len(requests)} запросов с датами")
print()

# Анализ по времени суток
print("=== АНАЛИЗ ПО ВРЕМЕНИ СУТОК ===")

# Извлекаем часы из дат
hours = np.array([dt.hour for dt in dates])

# Считаем запросы по часам
unique_hours, counts = np.unique(hours, return_counts=True)

print("Распределение запросов по часам:")
for hour, count in zip(unique_hours, counts):
    print(f"{hour:02d}:00 - {count} запросов")
print()

# Находим час с максимальным количеством запросов
max_hour_idx = np.argmax(counts)
peak_hour = unique_hours[max_hour_idx]
peak_count = counts[max_hour_idx]

print(f"Пиковое время: {peak_hour:02d}:00 с {peak_count} запросами")
print()

# Анализ по дням (если есть разные дни)
print("=== АНАЛИЗ ПО ДНЯМ ===")

dates_only = np.array([dt.date() for dt in dates])
unique_dates, date_counts = np.unique(dates_only, return_counts=True)

print("Распределение запросов по дням:")
for date, count in zip(unique_dates, date_counts):
    print(f"{date} - {count} запросов")
print()

# Средние времена ответа по часам
print("=== СРЕДНЕЕ ВРЕМЯ ОТВЕТА ПО ЧАСАМ ===")

for hour in unique_hours:
    # Находим все запросы в этот час
    hour_mask = hours == hour
    hour_times = requests_array[hour_mask, 0]
    avg_time = np.mean(hour_times)
    
    print(f"{hour:02d}:00 - Среднее время: {avg_time:.2f} мс ({len(hour_times)} запросов)")