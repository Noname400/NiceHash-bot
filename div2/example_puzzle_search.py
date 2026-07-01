#!/usr/bin/env python3
"""
Пример использования алгоритма деления для поиска в Bitcoin Puzzle
"""

from advanced_division import AdvancedDivision
from utils import DivisionAnalyzer, DivisionExporter
import json


class PuzzleRangeDivider:
    """Класс для деления диапазонов Bitcoin Puzzle"""
    
    # Известные puzzle диапазоны
    PUZZLES = {
        66: {'start': 2**65, 'end': 2**66 - 1, 'solved': False},
        67: {'start': 2**66, 'end': 2**67 - 1, 'solved': False},
        68: {'start': 2**67, 'end': 2**68 - 1, 'solved': False},
        69: {'start': 2**68, 'end': 2**69 - 1, 'solved': False},
        70: {'start': 2**69, 'end': 2**70 - 1, 'solved': False},
    }
    
    def __init__(self, puzzle_number):
        """
        Инициализация для конкретного puzzle
        :param puzzle_number: Номер puzzle (66-70)
        """
        if puzzle_number not in self.PUZZLES:
            raise ValueError(f"Puzzle {puzzle_number} не поддерживается")
        
        self.puzzle_number = puzzle_number
        self.puzzle_info = self.PUZZLES[puzzle_number]
        self.divider = AdvancedDivision(
            self.puzzle_info['start'],
            self.puzzle_info['end']
        )
    
    def create_worker_tasks(self, num_workers, strategy='balanced'):
        """
        Создает задания для воркеров
        :param num_workers: Количество воркеров
        :param strategy: Стратегия деления ('balanced', 'exponential', 'priority')
        :return: Список заданий
        """
        if strategy == 'balanced':
            tasks = self.divider.divide_balanced(num_workers)
        
        elif strategy == 'exponential':
            # Начинаем с малых диапазонов и увеличиваем
            base_size = 2**40
            tasks = self.divider.divide_exponential(base_size, growth_factor=1.5)
            tasks = tasks[:num_workers]  # Ограничиваем количество
        
        elif strategy == 'priority':
            # Делим на зоны с приоритетами
            total_range = self.puzzle_info['end'] - self.puzzle_info['start']
            
            # Первая четверть - высокий приоритет
            quarter = total_range // 4
            zones = [
                {
                    'start': self.puzzle_info['start'],
                    'end': self.puzzle_info['start'] + quarter,
                    'priority': 10,
                    'parts': num_workers // 2
                },
                {
                    'start': self.puzzle_info['start'] + quarter,
                    'end': self.puzzle_info['start'] + 2*quarter,
                    'priority': 7,
                    'parts': num_workers // 4
                },
                {
                    'start': self.puzzle_info['start'] + 2*quarter,
                    'end': self.puzzle_info['end'],
                    'priority': 5,
                    'parts': num_workers // 4
                }
            ]
            tasks = self.divider.divide_with_priority(zones)
        
        else:
            raise ValueError(f"Неизвестная стратегия: {strategy}")
        
        return tasks
    
    def export_tasks(self, tasks, output_dir='.'):
        """
        Экспортирует задания в различные форматы
        :param tasks: Список заданий
        :param output_dir: Директория для сохранения
        """
        base_name = f"puzzle_{self.puzzle_number}_tasks"
        
        results = {}
        
        # JSON
        json_file = f"{output_dir}/{base_name}.json"
        self.divider.export_parts_json(tasks, json_file)
        results['json'] = json_file
        
        # CSV
        csv_file = f"{output_dir}/{base_name}.csv"
        DivisionExporter.to_csv(tasks, csv_file)
        results['csv'] = csv_file
        
        # TXT
        txt_file = f"{output_dir}/{base_name}.txt"
        DivisionExporter.to_txt(tasks, txt_file)
        results['txt'] = txt_file
        
        # Python list
        py_file = f"{output_dir}/{base_name}.py"
        DivisionExporter.to_python_list(tasks, py_file)
        results['py'] = py_file
        
        return results
    
    def get_puzzle_info(self):
        """Возвращает информацию о puzzle"""
        return {
            'puzzle_number': self.puzzle_number,
            'start': self.puzzle_info['start'],
            'end': self.puzzle_info['end'],
            'start_hex': hex(self.puzzle_info['start']),
            'end_hex': hex(self.puzzle_info['end']),
            'total_keys': self.puzzle_info['end'] - self.puzzle_info['start'] + 1,
            'bits': self.puzzle_number,
            'solved': self.puzzle_info['solved']
        }
    
    def estimate_search_time(self, keys_per_second, num_workers=1):
        """
        Оценивает время поиска
        :param keys_per_second: Скорость проверки ключей (на один воркер)
        :param num_workers: Количество воркеров
        :return: Оценка времени
        """
        total_keys = self.puzzle_info['end'] - self.puzzle_info['start'] + 1
        total_speed = keys_per_second * num_workers
        
        # В среднем нужно проверить половину диапазона
        avg_keys = total_keys // 2
        
        seconds = avg_keys / total_speed
        minutes = seconds / 60
        hours = minutes / 60
        days = hours / 24
        years = days / 365.25
        
        return {
            'total_keys': total_keys,
            'average_keys_to_check': avg_keys,
            'keys_per_second': total_speed,
            'estimated_seconds': seconds,
            'estimated_minutes': minutes,
            'estimated_hours': hours,
            'estimated_days': days,
            'estimated_years': years
        }


def main():
    """Примеры использования для Bitcoin Puzzle"""
    print("=== Bitcoin Puzzle Range Divider ===\n")
    
    # Выбираем puzzle
    puzzle_num = 66
    divider = PuzzleRangeDivider(puzzle_num)
    
    # Информация о puzzle
    print(f"Информация о Puzzle {puzzle_num}:")
    info = divider.get_puzzle_info()
    for key, value in info.items():
        print(f"  {key}: {value}")
    
    # Оценка времени
    print("\n" + "="*50)
    print("Оценка времени поиска:")
    
    # Примерная скорость современной видеокарты
    speeds = {
        'CPU (1 ядро)': 1_000_000,           # 1 MKey/s
        'GPU (средняя)': 100_000_000,        # 100 MKey/s
        'GPU (мощная)': 1_000_000_000,       # 1 GKey/s
        'ASIC (гипотетический)': 10_000_000_000  # 10 GKey/s
    }
    
    for device, speed in speeds.items():
        estimate = divider.estimate_search_time(speed, num_workers=1)
        print(f"\n{device} ({speed:,} keys/s):")
        print(f"  Примерное время: {estimate['estimated_years']:.2e} лет")
        print(f"  Или {estimate['estimated_days']:.2e} дней")
    
    # Создание заданий для воркеров
    print("\n" + "="*50)
    print("Создание заданий для воркеров:\n")
    
    strategies = ['balanced', 'exponential', 'priority']
    num_workers = 10
    
    for strategy in strategies:
        print(f"Стратегия: {strategy}")
        tasks = divider.create_worker_tasks(num_workers, strategy)
        
        # Анализ
        stats = DivisionAnalyzer.analyze_parts(tasks)
        print(f"  Создано частей: {stats['total_parts']}")
        print(f"  Сбалансировано: {stats['is_balanced']}")
        print(f"  Мин. размер: {stats['min_size_hex']}")
        print(f"  Макс. размер: {stats['max_size_hex']}")
        print()
    
    # Экспорт заданий
    print("="*50)
    print("Экспорт заданий для стратегии 'balanced':")
    tasks = divider.create_worker_tasks(20, 'balanced')
    files = divider.export_tasks(tasks)
    
    for format_type, filepath in files.items():
        print(f"  {format_type.upper()}: {filepath}")
    
    # Пример для нескольких puzzle
    print("\n" + "="*50)
    print("Сравнение сложности разных puzzle:\n")
    
    for puzzle_num in [66, 67, 68, 69, 70]:
        p_divider = PuzzleRangeDivider(puzzle_num)
        p_info = p_divider.get_puzzle_info()
        estimate = p_divider.estimate_search_time(1_000_000_000, num_workers=100)
        
        print(f"Puzzle {puzzle_num} ({puzzle_num} бит):")
        print(f"  Всего ключей: {p_info['total_keys']:,}")
        print(f"  Время поиска (100 GPU по 1 GKey/s): {estimate['estimated_years']:.2e} лет")
        print()
    
    print("Готово! Все файлы созданы.")


if __name__ == "__main__":
    main()
