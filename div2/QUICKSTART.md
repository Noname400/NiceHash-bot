# 🚀 Быстрый старт

Это краткое руководство поможет быстро начать работу с алгоритмом деления secp256k1.

## 📦 Установка

Проект не требует дополнительных зависимостей, только Python 3.6+:

```bash
cd div2
python3 --version  # Проверьте версию Python
```

## ⚡ Быстрые примеры

### 1. Базовое деление диапазона

```bash
python3 secp256k1_division.py
```

Покажет примеры:
- Деление на 4 части
- Деление с максимальным размером
- Поиск средней точки
- Деление по битам

### 2. Продвинутые методы

```bash
python3 advanced_division.py
```

Демонстрирует:
- Деление с приоритетами
- Балансировку для воркеров
- Экспоненциальное деление
- Паттерны (Фибоначчи, степени 2)
- Адаптивное деление

### 3. Работа с Bitcoin Puzzle

```bash
python3 example_puzzle_search.py
```

Примеры для Bitcoin Puzzle 66-70:
- Информация о диапазонах
- Оценка времени поиска
- Создание заданий для воркеров
- Экспорт в разные форматы

### 4. Интеграция с поисковыми системами

```bash
python3 integration_example.py
```

Создает:
- Скрипты для воркеров
- Конфигурацию для возобновления
- Скрипт мониторинга прогресса

## 📝 Практические примеры кода

### Пример 1: Простое деление

```python
from secp256k1_division import Secp256k1Division

# Ваш диапазон
start = 0x20000000000000000
end = 0x40000000000000000

# Создаем делитель
divider = Secp256k1Division(start, end)

# Делим на 10 частей
parts = divider.divide_by_parts(10)

# Выводим результат
for part in parts:
    print(f"Часть {part['part_number']}: {part['start_hex']} - {part['end_hex']}")
```

### Пример 2: Создание заданий для GPU

```python
from advanced_division import AdvancedDivision

# Диапазон puzzle 66
start = 2**65
end = 2**66 - 1

divider = AdvancedDivision(start, end)

# 8 GPU
workers = divider.divide_balanced(8)

# Экспорт заданий
divider.export_parts_json(workers, 'gpu_tasks.json')

print(f"Создано {len(workers)} заданий для GPU")
```

### Пример 3: Анализ и валидация

```python
from utils import DivisionAnalyzer

# Анализируем результат
stats = DivisionAnalyzer.analyze_parts(parts)

print(f"Всего частей: {stats['total_parts']}")
print(f"Сбалансировано: {stats['is_balanced']}")
print(f"Размер части: {stats['avg_size_hex']}")

# Проверяем полноту покрытия
validation = DivisionAnalyzer.validate_coverage(parts, start, end)
if validation['valid']:
    print("✓ Покрытие полное, без пробелов")
else:
    print("✗ Есть проблемы с покрытием")
```

### Пример 4: Экспорт результатов

```python
from utils import DivisionExporter

# Экспортируем в разные форматы
DivisionExporter.to_csv(parts, 'ranges.csv')
DivisionExporter.to_txt(parts, 'ranges.txt')
DivisionExporter.to_python_list(parts, 'ranges.py')

print("Экспорт завершен!")
```

## 🎯 Типичные сценарии использования

### Сценарий 1: Распределенный поиск

```python
from advanced_division import AdvancedDivision

# 1. Создаем задания для 100 машин
divider = AdvancedDivision(start, end)
tasks = divider.divide_balanced(100)

# 2. Экспортируем
divider.export_parts_json(tasks, 'tasks.json')

# 3. Каждая машина получает свой диапазон из tasks.json
# 4. Запускаете поиск параллельно на всех машинах
```

### Сценарий 2: Поиск с приоритетами

```python
# Определяем зоны с разными приоритетами
priority_zones = [
    # Высокий приоритет - начало диапазона
    {'start': start, 'end': start + (end-start)//4, 'priority': 10, 'parts': 50},
    
    # Средний приоритет - середина
    {'start': start + (end-start)//4, 'end': start + (end-start)*3//4, 'priority': 5, 'parts': 30},
    
    # Низкий приоритет - конец
    {'start': start + (end-start)*3//4, 'end': end, 'priority': 1, 'parts': 20}
]

parts = divider.divide_with_priority(priority_zones)

# Сортируем по приоритету (сначала самые важные)
sorted_parts = sorted(parts, key=lambda x: x['priority'], reverse=True)
```

### Сценарий 3: Постепенный поиск (exponential)

```python
# Начинаем с малых диапазонов, постепенно увеличиваем
base_size = 2**40  # Начальный размер
growth = 1.5       # Коэффициент роста

parts = divider.divide_exponential(base_size, growth)

# Ищем последовательно, увеличивая диапазон
for part in parts:
    print(f"Поиск в диапазоне размером {hex(part['size'])}")
    # ваш_поиск(part['start'], part['end'])
```

## 📊 Форматы экспорта

### JSON (для программ)
```python
divider.export_parts_json(parts, 'output.json')
```

Структура:
```json
[
  {
    "part_number": 1,
    "start": "36893488147419103232",
    "end": "40582836962161013554",
    "start_hex": "0x20000000000000000",
    "end_hex": "0x23333333333333332",
    "size": "3689348814741910322"
  }
]
```

### CSV (для Excel)
```python
DivisionExporter.to_csv(parts, 'output.csv')
```

### TXT (для чтения)
```python
DivisionExporter.to_txt(parts, 'output.txt')
```

### Python List (для импорта)
```python
DivisionExporter.to_python_list(parts, 'output.py')
```

Затем можно использовать:
```python
from output import ranges

for start, end in ranges:
    # используйте start и end
    pass
```

## 🔍 Проверка результатов

После создания диапазонов всегда проверяйте:

```python
from utils import DivisionAnalyzer

# 1. Валидация
validation = DivisionAnalyzer.validate_coverage(parts, start, end)
print(f"Валидно: {validation['valid']}")

# 2. Пробелы
if validation['gaps']:
    print(f"Найдено пробелов: {len(validation['gaps'])}")
    for gap in validation['gaps']:
        print(f"  {gap}")

# 3. Пересечения
if validation['overlaps']:
    print(f"Найдено пересечений: {len(validation['overlaps'])}")
```

## 📚 Дополнительная информация

- **README.md** - Полная документация
- **example_puzzle_search.py** - Примеры для Bitcoin Puzzle
- **integration_example.py** - Интеграция с поисковыми системами
- **utils.py** - Утилиты анализа и экспорта

## 💡 Советы

1. **Для большого количества воркеров** - используйте `divide_balanced()`
2. **Для приоритетного поиска** - используйте `divide_with_priority()`
3. **Для постепенного увеличения** - используйте `divide_exponential()`
4. **Всегда проверяйте** покрытие через `validate_coverage()`
5. **Экспортируйте в JSON** для удобства распределения заданий

## ❓ Частые вопросы

**Q: Можно ли изменить размер части?**  
A: Да, используйте `divide_adaptive()` с целевым размером.

**Q: Как создать задания для конкретного количества машин?**  
A: Используйте `divide_balanced(num_workers=N)`.

**Q: Как возобновить прерванный поиск?**  
A: Используйте чекпоинты из `integration_example.py`.

**Q: Можно ли работать с любым диапазоном?**  
A: Да, но диапазон должен быть в пределах secp256k1.

## 🎉 Готово!

Теперь вы готовы использовать алгоритм деления secp256k1 для своих задач!

Запустите примеры и адаптируйте их под свои нужды.
