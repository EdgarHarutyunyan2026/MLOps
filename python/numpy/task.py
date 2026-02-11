import numpy as np
import librosa
import matplotlib.pyplot as plt
from scipy.signal import butter, filtfilt

# 1. Загрузка аудио
audio_path = "audio_file.wav"  # путь к вашему файлу
audio, sr = librosa.load(audio_path, sr=None)  # sr=None чтобы сохранить оригинальную частоту
print(f"Форма аудио: {audio.shape}, частота дискретизации: {sr}")

# 2. Нормализация
audio = audio / np.max(np.abs(audio))  # нормируем амплитуды в диапазон [-1, 1]

# 3. Низкочастотный фильтр
def lowpass_filter(signal, cutoff=0.2, order=4):
    b, a = butter(order, cutoff, btype='low')
    return filtfilt(b, a, signal)

filtered_audio = lowpass_filter(audio)

# 4. Визуализация сигнала
plt.figure(figsize=(12, 4))
plt.plot(audio[:2000], label='Оригинал')
plt.plot(filtered_audio[:2000], label='Фильтрованный', alpha=0.7)
plt.title("Аудио сигнал (первые 2000 точек)")
plt.legend()
plt.show()

# 5. Спектр сигнала
fft_audio = np.fft.fft(filtered_audio)
magnitude = np.abs(fft_audio)

plt.figure(figsize=(12, 4))
plt.plot(magnitude[:5000])  # показываем низкие частоты
plt.title("Амплитудный спектр фильтрованного аудио")
plt.show()
