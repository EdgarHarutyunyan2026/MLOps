# 📊 Seaborn & Matplotlib — Краткая шпаргалка

---

## Что такое Seaborn?

**Seaborn** — это Python библиотека для статистической визуализации данных,
построенная поверх Matplotlib. Создана специально для работы с DataFrame (pandas),
и позволяет строить красивые графики буквально в одну строку кода.

```
Matplotlib  →  низкий уровень, много кода, полный контроль
Seaborn     →  высокий уровень, мало кода, красиво по умолчанию
```

Seaborn не заменяет Matplotlib — он работает вместе с ним.
Под капотом каждый график seaborn — это всё равно объект Matplotlib.

---

## Зачем он нужен?

Seaborn используют когда нужно быстро **исследовать и понять данные** —
это называется EDA (Exploratory Data Analysis).

- Посмотреть как распределены значения в колонке
- Найти связи и корреляции между переменными
- Сравнить группы между собой
- Выявить выбросы и аномалии
- Визуализировать результаты модели машинного обучения

---

## ✅ Плюсы

| | |
|-|---|
| 🎨 | **Красиво по умолчанию** — не нужно настраивать цвета и стили вручную |
| 🐼 | **Работает с DataFrame напрямую** — передаёшь `data=df, x="col"` и готово |
| 📉 | **Статистика встроена** — автоматически считает среднее, доверительный интервал, KDE |
| 🔣 | **Мало кода** — то что в Matplotlib займёт 20 строк, в seaborn делается в 3 |
| 🎛️ | **hue, size, style** — легко добавить 3-4 измерения на один график |
| 📐 | **FacetGrid и pairplot** — мощные инструменты для мульти-графиков |

---

## ❌ Минусы

| | |
|-|---|
| 🐢 | **Медленнее Matplotlib** — большие датасеты могут рендериться долго |
| 🔧 | **Меньше контроля** — тонкая настройка всё равно требует знания Matplotlib |
| 📦 | **Только статистика** — не подходит для географических карт, 3D, анимаций |
| 📖 | **Документация** — не всегда очевидно как изменить конкретную деталь графика |
| 🔄 | **API меняется** — старый код на seaborn 0.11 может не работать на 0.13 |

---

## Seaborn vs Matplotlib — когда что использовать?

| Задача | Что использовать |
|--------|-----------------|
| Быстрый анализ данных (EDA) | ✅ Seaborn |
| Красивые статистические графики | ✅ Seaborn |
| Полный контроль над каждым элементом | ✅ Matplotlib |
| 3D графики и поверхности | ✅ Matplotlib |
| Простые графики (bar, pie, line) | ✅ Matplotlib |
| Корреляции, распределения, регрессии | ✅ Seaborn |

---

```bash
pip install seaborn matplotlib numpy pandas
```
```python
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
```

---

---

## Seaborn — Распределения

| Функция | Что делает | Ключевые параметры |
|---------|------------|--------------------|
| `histplot()` | Гистограмма | `bins`, `kde`, `stat`, `hue` |
| `kdeplot()` | Кривая плотности | `fill`, `bw_adjust`, `hue` |
| `displot()` | Гистограмма / KDE / ECDF | `kind`, `col`, `row`, `hue` |
| `boxplot()` | Ящик с усами | `whis`, `showfliers`, `hue` |
| `violinplot()` | Violin (boxplot + KDE) | `split`, `inner`, `hue` |

## Seaborn — Связи

| Функция | Что делает | Ключевые параметры |
|---------|------------|--------------------|
| `scatterplot()` | Точечный график | `hue`, `size`, `style` |
| `lineplot()` | Линейный / тренд | `hue`, `ci`, `markers` |
| `regplot()` | Регрессия + точки | `ci`, `order`, `line_kws` |
| `jointplot()` | 2 переменные + их распределения | `kind`, `hue`, `ratio` |

## Seaborn — Категории

| Функция | Что делает | Ключевые параметры |
|---------|------------|--------------------|
| `barplot()` | Среднее по категориям | `estimator`, `hue`, `order` |
| `countplot()` | Подсчёт по категориям | `hue`, `order`, `palette` |
| `stripplot()` | Все точки по категориям | `jitter`, `dodge`, `hue` |

## Seaborn — Мульти-графики

| Функция | Что делает | Ключевые параметры |
|---------|------------|--------------------|
| `pairplot()` | Все пары переменных | `hue`, `kind`, `diag_kind`, `corner` |
| `heatmap()` | Тепловая карта матрицы | `annot`, `fmt`, `cmap`, `linewidths` |
| `FacetGrid()` | Сетка графиков по категориям | `col`, `row`, `hue`, `col_wrap` |

---

## Быстрые примеры

```python
# Распределение
sns.histplot(data=df, x="col", kde=True, hue="category")
sns.kdeplot(data=df, x="col", fill=True, hue="category")
sns.displot(data=df, x="col", kind="kde", col="category")

# Категории
sns.barplot(data=df, x="cat", y="val", hue="group")
sns.countplot(data=df, x="cat", hue="group")
sns.boxplot(data=df, x="cat", y="val", hue="group")
sns.violinplot(data=df, x="cat", y="val", split=True)
sns.stripplot(data=df, x="cat", y="val", jitter=True)

# Связи
sns.scatterplot(data=df, x="x", y="y", hue="cat", size="val")
sns.lineplot(data=df, x="x", y="y", hue="cat")
sns.regplot(data=df, x="x", y="y", ci=95)
sns.heatmap(df.corr(), annot=True, fmt=".2f", cmap="coolwarm")

# Мульти
sns.pairplot(df, hue="category", diag_kind="kde")
sns.jointplot(data=df, x="x", y="y", kind="scatter", hue="cat")

g = sns.FacetGrid(df, col="cat", hue="group")
g.map_dataframe(sns.scatterplot, x="x", y="y")
g.add_legend()
```

---

## Встроенные датасеты

```python
tips     = sns.load_dataset("tips")      # чаевые в ресторане
penguins = sns.load_dataset("penguins")  # пингвины
titanic  = sns.load_dataset("titanic")   # Титаник
flights  = sns.load_dataset("flights")   # авиарейсы
```

## Темы оформления

```python
sns.set_theme(style="darkgrid")   # darkgrid | whitegrid | dark | white | ticks
```

---


*Документация → [seaborn.pydata.org](https://seaborn.pydata.org)*