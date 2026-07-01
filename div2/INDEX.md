# 📑 Индекс проекта div2

## 🎯 О проекте

**Алгоритм деления secp256k1** - полнофункциональный инструмент для деления диапазонов ключей эллиптической кривой secp256k1 с различными стратегиями, анализом и экспортом.

---

## 📚 С чего начать?

### Новичкам:
1. 📖 Читайте **[QUICKSTART.md](QUICKSTART.md)** - быстрый старт за 5 минут
2. 🚀 Запустите `python3 secp256k1_division.py` - базовые примеры
3. 💡 Изучите **[README.md](README.md)** - полная документация

### Опытным пользователям:
1. 📊 **[PROJECT_INFO.md](PROJECT_INFO.md)** - обзор архитектуры
2. 📁 **[FILES_OVERVIEW.txt](FILES_OVERVIEW.txt)** - структура файлов
3. 🔧 Импортируйте модули и используйте

---

## 📂 Основные модули

### 🔹 [secp256k1_division.py](secp256k1_division.py)
**Базовый класс деления** (8.7 KB)

```python
from secp256k1_division import Secp256k1Division

divider = Secp256k1Division(start, end)
parts = divider.divide_by_parts(10)
```

**Методы:**
- `divide_by_parts(n)` - деление на N частей
- `divide_by_bits(bits)` - деление по битам
- `divide_with_conditions(conditions)` - деление с условиями
- `get_middle_point()` - средняя точка
- `get_range_info()` - информация о диапазоне

---

### 🔹 [advanced_division.py](advanced_division.py)
**Продвинутые алгоритмы** (12 KB)

```python
from advanced_division import AdvancedDivision

divider = AdvancedDivision(start, end)
workers = divider.divide_balanced(100)
```

**Методы:**
- `divide_with_priority(zones)` - приоритетные зоны
- `divide_balanced(workers)` - балансировка
- `divide_exponential(base, growth)` - экспоненциальное
- `divide_by_pattern(type)` - по паттернам
- `divide_adaptive(target, tolerance)` - адаптивное
- `export_parts_json(parts, file)` - экспорт в JSON

---

### 🔹 [utils.py](utils.py)
**Анализ и экспорт** (11 KB)

```python
from utils import DivisionAnalyzer, DivisionExporter

stats = DivisionAnalyzer.analyze_parts(parts)
DivisionExporter.to_csv(parts, 'output.csv')
```

**Классы:**
- `DivisionAnalyzer` - анализ и валидация
- `DivisionExporter` - экспорт в форматы

---

## 🎓 Примеры использования

### 🔹 [example_puzzle_search.py](example_puzzle_search.py)
**Bitcoin Puzzle** (9.2 KB)

```bash
python3 example_puzzle_search.py
```

**Возможности:**
- Работа с Puzzle 66-70
- Создание заданий для воркеров
- Оценка времени поиска
- Экспорт в разные форматы

---

### 🔹 [integration_example.py](integration_example.py)
**Интеграция с поиском** (14 KB)

```bash
python3 integration_example.py
```

**Создает:**
- Скрипты воркеров (worker_*_search.py)
- Конфигурацию возобновления (search_config.json)
- Скрипт мониторинга (monitor.py)
- Систему чекпоинтов

---

## 📖 Документация

| Файл | Назначение |
|------|-----------|
| **[README.md](README.md)** | Полная документация проекта |
| **[QUICKSTART.md](QUICKSTART.md)** | Руководство по быстрому старту |
| **[PROJECT_INFO.md](PROJECT_INFO.md)** | Обзор проекта и статистика |
| **[FILES_OVERVIEW.txt](FILES_OVERVIEW.txt)** | Структура и описание файлов |
| **[INDEX.md](INDEX.md)** | Этот файл - навигация |

---

## 🔄 Типичный workflow

```python
# 1. Импорт
from advanced_division import AdvancedDivision
from utils import DivisionAnalyzer, DivisionExporter

# 2. Создание диапазона
start = 0x20000000000000000
end = 0x40000000000000000
divider = AdvancedDivision(start, end)

# 3. Деление (выберите стратегию)
workers = divider.divide_balanced(100)           # Равномерно
# или
parts = divider.divide_exponential(2**40, 2)     # Экспоненциально
# или
zones = [...]
parts = divider.divide_with_priority(zones)      # С приоритетами

# 4. Анализ
stats = DivisionAnalyzer.analyze_parts(workers)
print(f"Сбалансировано: {stats['is_balanced']}")

# 5. Валидация
validation = DivisionAnalyzer.validate_coverage(workers, start, end)
print(f"Валидно: {validation['valid']}")

# 6. Экспорт
divider.export_parts_json(workers, 'tasks.json')
DivisionExporter.to_csv(workers, 'tasks.csv')

# 7. Использование
for worker in workers:
    # ваш_поиск(worker['start'], worker['end'])
    pass
```

---

## 🎯 Применение

### Bitcoin Puzzle
```python
from advanced_division import AdvancedDivision

# Puzzle 66
divider = AdvancedDivision(2**65, 2**66-1)
workers = divider.divide_balanced(100)
divider.export_parts_json(workers, 'puzzle66.json')
```

### Распределенные вычисления
```python
# Создаем задания для кластера машин
tasks = divider.divide_balanced(num_machines)

# На каждой машине
for task in my_tasks:
    search(task['start'], task['end'])
```

### Приоритетный поиск
```python
# Ищем сначала в важных зонах
zones = [
    {'start': s1, 'end': e1, 'priority': 10, 'parts': 50},
    {'start': s2, 'end': e2, 'priority': 5, 'parts': 30}
]
parts = divider.divide_with_priority(zones)
```

---

## 📊 Форматы экспорта

### JSON (программное использование)
```python
divider.export_parts_json(parts, 'output.json')
```

### CSV (Excel/таблицы)
```python
DivisionExporter.to_csv(parts, 'output.csv')
```

### TXT (чтение человеком)
```python
DivisionExporter.to_txt(parts, 'output.txt')
```

### Python List (импорт в код)
```python
DivisionExporter.to_python_list(parts, 'output.py')
# Затем: from output import ranges
```

---

## 🛠️ Стратегии деления

| Стратегия | Метод | Применение |
|-----------|-------|------------|
| Равномерное | `divide_by_parts(n)` | Балансировка для N воркеров |
| По битам | `divide_by_bits(bits)` | Деление по размеру в битах |
| Приоритетное | `divide_with_priority(zones)` | Зоны с разными приоритетами |
| Экспоненциальное | `divide_exponential(base, growth)` | Постепенное увеличение |
| Фибоначчи | `divide_by_pattern('fibonacci')` | Паттерн Фибоначчи |
| Степени 2 | `divide_by_pattern('powers_of_2')` | По степеням двойки |
| Адаптивное | `divide_adaptive(target, tolerance)` | С целевым размером |
| Условное | `divide_with_conditions(conditions)` | Кастомные условия |

---

## 🚀 Быстрые команды

```bash
# Примеры
python3 secp256k1_division.py          # Базовые
python3 advanced_division.py           # Продвинутые
python3 example_puzzle_search.py       # Bitcoin Puzzle
python3 integration_example.py         # Интеграция
python3 utils.py                       # Анализ

# Просмотр документации
cat README.md                          # Полная документация
cat QUICKSTART.md                      # Быстрый старт
cat FILES_OVERVIEW.txt                 # Обзор файлов

# Просмотр результатов
cat puzzle_66_tasks.json | python3 -m json.tool | head -50
cat parts_equal.txt
```

---

## 📈 Статистика проекта

- **Строк кода:** ~1500+
- **Функций:** 40+
- **Стратегий деления:** 8
- **Форматов экспорта:** 4
- **Примеров:** 15+
- **Документов:** 5

---

## ✨ Ключевые особенности

✅ Нет внешних зависимостей (только Python 3.6+)  
✅ Модульная архитектура  
✅ 8 стратегий деления  
✅ Полная валидация и анализ  
✅ 4 формата экспорта  
✅ Готовые примеры  
✅ Интеграция с поисковыми системами  
✅ Подробная документация  

---

## 🎓 Обучение

### Уровень 1: Новичок
1. Прочитайте [QUICKSTART.md](QUICKSTART.md)
2. Запустите `python3 secp256k1_division.py`
3. Попробуйте изменить диапазон в примерах

### Уровень 2: Пользователь
1. Изучите [README.md](README.md)
2. Запустите все примеры
3. Создайте свой первый скрипт с делением

### Уровень 3: Эксперт
1. Изучите [PROJECT_INFO.md](PROJECT_INFO.md)
2. Интегрируйте с вашим поисковым алгоритмом
3. Расширьте функционал под свои нужды

---

## 🔗 Навигация

### Документация
- [README.md](README.md) - Полная документация
- [QUICKSTART.md](QUICKSTART.md) - Быстрый старт
- [PROJECT_INFO.md](PROJECT_INFO.md) - Обзор проекта
- [FILES_OVERVIEW.txt](FILES_OVERVIEW.txt) - Структура файлов

### Модули
- [secp256k1_division.py](secp256k1_division.py) - Базовый класс
- [advanced_division.py](advanced_division.py) - Продвинутые методы
- [utils.py](utils.py) - Анализ и экспорт

### Примеры
- [example_puzzle_search.py](example_puzzle_search.py) - Bitcoin Puzzle
- [integration_example.py](integration_example.py) - Интеграция

---

## 💡 Советы

1. Начинайте с простых примеров
2. Всегда валидируйте результаты
3. Выбирайте подходящую стратегию деления
4. Экспортируйте в удобный формат
5. Тестируйте на малых диапазонах

---

## 🎉 Готово!

Проект полностью готов к использованию. Выберите нужную документацию из списка выше и начинайте работу!

**Создано:** 2026-07-01  
**Версия:** 1.0  
**Python:** 3.6+

---

*Для вопросов изучите документацию и запустите примеры.*
