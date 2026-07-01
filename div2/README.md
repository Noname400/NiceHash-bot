# Алгоритм деления secp256k1

Полный набор инструментов для деления диапазонов ключей secp256k1 с различными условиями, анализом и экспортом.

## 📋 Содержание

- [Возможности](#возможности)
- [Файлы проекта](#файлы-проекта)
- [Базовое использование](#базовое-использование)
- [Продвинутые методы](#продвинутые-методы)
- [Анализ и экспорт](#анализ-и-экспорт)
- [Примеры](#примеры)

## 🚀 Возможности

### Базовые функции (secp256k1_division.py)
- ✅ Деление диапазона на равные части
- ✅ Деление с условием максимального размера части
- ✅ Деление по количеству бит
- ✅ Кастомные точки разделения
- ✅ Информация о диапазонах
- ✅ Поиск средней точки

### Продвинутые функции (advanced_division.py)
- ✅ Деление с приоритетными зонами
- ✅ Балансировка для нескольких воркеров
- ✅ Экспоненциальное деление
- ✅ Деление по математическим паттернам (Фибоначчи, степени двойки)
- ✅ Адаптивное деление с целевым размером
- ✅ Экспорт в JSON

### Утилиты (utils.py)
- ✅ Анализ статистики частей
- ✅ Сравнение методов деления
- ✅ Валидация полноты покрытия
- ✅ Экспорт в CSV, TXT, Python списки
- ✅ Детальные отчеты

## 📁 Файлы проекта

| Файл | Описание |
|------|----------|
| `secp256k1_division.py` | Базовый класс деления с основными методами |
| `advanced_division.py` | Расширенные алгоритмы деления |
| `utils.py` | Утилиты анализа, валидации и экспорта |
| `README.md` | Документация проекта |

## 💻 Базовое использование

```python
from secp256k1_division import Secp256k1Division

# Создаем диапазон
start = 0x1000000000000000
end = 0x2000000000000000
divider = Secp256k1Division(start, end)

# Получаем информацию о диапазоне
info = divider.get_range_info()
print(info)

# Делим на 4 части
parts = divider.divide_by_parts(4)

# Делим с условиями
conditions = {'max_part_size': 0x100000000000000}
parts = divider.divide_with_conditions(conditions)

# Делим по битам
parts = divider.divide_by_bits(40)  # 40 бит на часть

# Находим среднюю точку
middle = divider.get_middle_point()
```

## 🔬 Продвинутые методы

```python
from advanced_division import AdvancedDivision

divider = AdvancedDivision(start, end)

# 1. Деление с приоритетами
priority_zones = [
    {'start': 0x20000000000000000, 'end': 0x25000000000000000, 'priority': 1, 'parts': 2},
    {'start': 0x25000000000000000, 'end': 0x30000000000000000, 'priority': 5, 'parts': 8}
]
parts = divider.divide_with_priority(priority_zones)

# 2. Балансировка для воркеров
workers = divider.divide_balanced(num_workers=8)

# 3. Экспоненциальное деление
parts = divider.divide_exponential(base_size=2**40, growth_factor=2)

# 4. Деление по паттернам
parts = divider.divide_by_pattern('fibonacci')
parts = divider.divide_by_pattern('powers_of_2')

# 5. Адаптивное деление
parts = divider.divide_adaptive(target_size=0x1000000000000000, tolerance=0.1)

# 6. Экспорт в JSON
divider.export_parts_json(parts, 'results.json')
```

## 📊 Анализ и экспорт

```python
from utils import DivisionAnalyzer, DivisionExporter

# Анализ частей
stats = DivisionAnalyzer.analyze_parts(parts)
print(f"Всего частей: {stats['total_parts']}")
print(f"Сбалансировано: {stats['is_balanced']}")

# Сравнение двух методов
comparison = DivisionAnalyzer.compare_divisions(parts1, parts2, "Метод 1", "Метод 2")
DivisionAnalyzer.print_comparison(comparison)

# Валидация покрытия
validation = DivisionAnalyzer.validate_coverage(parts, start, end)
print(f"Валидно: {validation['valid']}")
print(f"Пробелы: {len(validation['gaps'])}")
print(f"Пересечения: {len(validation['overlaps'])}")

# Экспорт в разные форматы
DivisionExporter.to_csv(parts, 'output.csv')
DivisionExporter.to_txt(parts, 'output.txt')
DivisionExporter.to_python_list(parts, 'output.py')
```

## 📖 Примеры

### Запуск встроенных примеров

```bash
# Базовые примеры
python3 secp256k1_division.py

# Продвинутые примеры
python3 advanced_division.py

# Примеры анализа и экспорта
python3 utils.py
```

### Пример: Поиск в диапазоне puzzle 66

```python
from advanced_division import AdvancedDivision

# Puzzle 66: 2^65 до 2^66 - 1
start = 2**65
end = 2**66 - 1

divider = AdvancedDivision(start, end)

# Делим для 100 воркеров
workers = divider.divide_balanced(100)

# Экспортируем задания
divider.export_parts_json(workers, 'puzzle66_workers.json')

print(f"Создано {len(workers)} заданий для воркеров")
```

### Пример: Приоритетный поиск

```python
# Создаем зоны с разными приоритетами
priority_zones = [
    {'start': start, 'end': start + (end-start)//10, 'priority': 10, 'parts': 100},  # Высокий
    {'start': start + (end-start)//10, 'end': end//2, 'priority': 5, 'parts': 50},  # Средний
    {'start': end//2, 'end': end, 'priority': 1, 'parts': 10}  # Низкий
]

parts = divider.divide_with_priority(priority_zones)

# Сортируем по приоритету
sorted_parts = sorted(parts, key=lambda x: x['priority'], reverse=True)
```

## 🔧 Параметры кривой secp256k1

- **Максимальное значение:** `0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141`
- **Используется в:** Bitcoin, Ethereum и других криптовалютах
- **Размер:** 256 бит
- **Порядок группы:** ~2^256

## 📝 Структура результата деления

Каждая часть содержит:

```python
{
    'part_number': 1,           # Номер части
    'start': 123456789,         # Начало (decimal)
    'end': 223456789,           # Конец (decimal)
    'start_hex': '0x...',       # Начало (hex)
    'end_hex': '0x...',         # Конец (hex)
    'size': 100000000,          # Размер диапазона
    # ... дополнительные поля в зависимости от метода
}
```

## 🎯 Использование для поиска ключей

```python
# Пример интеграции с поисковым алгоритмом
from advanced_division import AdvancedDivision

def search_in_range(start, end):
    """Ваша функция поиска"""
    pass

# Создаем задания
divider = AdvancedDivision(puzzle_start, puzzle_end)
tasks = divider.divide_balanced(num_workers=10)

# Распределяем по воркерам
for task in tasks:
    search_in_range(task['start'], task['end'])
```

## 📄 Лицензия

Этот проект создан для образовательных целей и работы с криптографией secp256k1.
