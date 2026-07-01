#!/usr/bin/env python3
"""
Стратегический планировщик для поиска в Puzzle 135 методом Кенгуру
Различные стратегии выбора диапазонов для оптимального поиска
"""

import json
from puzzle_135_kangaroo import Puzzle135Kangaroo


class KangarooStrategy:
    """Класс для планирования стратегии поиска"""
    
    def __init__(self):
        self.puzzle = Puzzle135Kangaroo()
        self.all_ranges = self.puzzle.divide_to_125bit_ranges()
    
    def strategy_sequential(self, start_from=1, num_ranges=None):
        """
        Стратегия последовательного поиска
        Начинаем с первого диапазона и идем по порядку
        """
        if num_ranges is None:
            num_ranges = len(self.all_ranges)
        
        selected = []
        for i in range(start_from - 1, min(start_from - 1 + num_ranges, len(self.all_ranges))):
            selected.append({
                **self.all_ranges[i],
                'priority': i + 1,
                'strategy': 'sequential'
            })
        
        return {
            'strategy_name': 'Последовательный поиск',
            'description': f'Поиск начинается с диапазона {start_from} и идет по порядку',
            'ranges': selected,
            'total_ranges': len(selected)
        }
    
    def strategy_middle_out(self, num_ranges=10):
        """
        Стратегия от середины к краям
        Начинаем с середины диапазона и расходимся в обе стороны
        """
        middle = len(self.all_ranges) // 2
        selected = []
        
        # Берем диапазоны вокруг середины
        half = num_ranges // 2
        start_idx = max(0, middle - half)
        end_idx = min(len(self.all_ranges), middle + half)
        
        for i in range(start_idx, end_idx):
            distance_from_middle = abs(i - middle)
            selected.append({
                **self.all_ranges[i],
                'priority': distance_from_middle + 1,
                'strategy': 'middle_out',
                'distance_from_middle': distance_from_middle
            })
        
        # Сортируем по близости к середине
        selected.sort(key=lambda x: x['distance_from_middle'])
        
        return {
            'strategy_name': 'От середины к краям',
            'description': 'Поиск начинается с середины и расходится в обе стороны',
            'middle_range': middle,
            'ranges': selected,
            'total_ranges': len(selected)
        }
    
    def strategy_edges_first(self, num_ranges=10):
        """
        Стратегия начала и конца
        Начинаем с краев диапазона
        """
        selected = []
        
        # Берем по половине из начала и конца
        half = num_ranges // 2
        
        # Начало
        for i in range(half):
            selected.append({
                **self.all_ranges[i],
                'priority': i + 1,
                'strategy': 'edges_first',
                'position': 'start'
            })
        
        # Конец
        for i in range(len(self.all_ranges) - half, len(self.all_ranges)):
            selected.append({
                **self.all_ranges[i],
                'priority': len(selected) + 1,
                'strategy': 'edges_first',
                'position': 'end'
            })
        
        return {
            'strategy_name': 'Сначала края',
            'description': 'Поиск начинается с начальных и конечных диапазонов',
            'ranges': selected,
            'total_ranges': len(selected)
        }
    
    def strategy_skip_pattern(self, skip=10, num_ranges=50):
        """
        Стратегия пропусков
        Берем каждый N-й диапазон для покрытия всего пространства
        """
        selected = []
        
        for i in range(0, len(self.all_ranges), skip):
            if len(selected) >= num_ranges:
                break
            
            selected.append({
                **self.all_ranges[i],
                'priority': len(selected) + 1,
                'strategy': 'skip_pattern',
                'skip_distance': skip
            })
        
        return {
            'strategy_name': f'Шаг через {skip}',
            'description': f'Берется каждый {skip}-й диапазон для равномерного покрытия',
            'skip_distance': skip,
            'coverage_percentage': (len(selected) / len(self.all_ranges)) * 100,
            'ranges': selected,
            'total_ranges': len(selected)
        }
    
    def strategy_random_sample(self, num_ranges=20, seed=42):
        """
        Стратегия случайного выбора
        Случайно выбираем диапазоны из всего множества
        """
        import random
        random.seed(seed)
        
        # Случайно выбираем индексы
        indices = random.sample(range(len(self.all_ranges)), min(num_ranges, len(self.all_ranges)))
        indices.sort()
        
        selected = []
        for priority, idx in enumerate(indices, 1):
            selected.append({
                **self.all_ranges[idx],
                'priority': priority,
                'strategy': 'random_sample',
                'original_index': idx + 1
            })
        
        return {
            'strategy_name': 'Случайная выборка',
            'description': f'Случайно выбрано {num_ranges} диапазонов (seed={seed})',
            'seed': seed,
            'ranges': selected,
            'total_ranges': len(selected)
        }
    
    def strategy_quartiles(self, ranges_per_quartile=5):
        """
        Стратегия квартилей
        Берем диапазоны из каждой четверти
        """
        quartile_size = len(self.all_ranges) // 4
        selected = []
        
        quartile_names = ['Первая четверть', 'Вторая четверть', 'Третья четверть', 'Четвертая четверть']
        
        for q in range(4):
            start_idx = q * quartile_size
            end_idx = (q + 1) * quartile_size if q < 3 else len(self.all_ranges)
            
            # Берем диапазоны из этой четверти
            for i in range(start_idx, min(start_idx + ranges_per_quartile, end_idx)):
                selected.append({
                    **self.all_ranges[i],
                    'priority': len(selected) + 1,
                    'strategy': 'quartiles',
                    'quartile': q + 1,
                    'quartile_name': quartile_names[q]
                })
        
        return {
            'strategy_name': 'По квартилям',
            'description': f'По {ranges_per_quartile} диапазонов из каждой четверти',
            'ranges': selected,
            'total_ranges': len(selected)
        }
    
    def strategy_custom_priorities(self, priority_zones):
        """
        Пользовательская стратегия с приоритетами
        :param priority_zones: Список зон с приоритетами
            [{'start_range': 1, 'end_range': 50, 'priority': 10}, ...]
        """
        selected = []
        
        for zone in priority_zones:
            start_r = zone['start_range'] - 1
            end_r = zone['end_range']
            priority = zone['priority']
            
            for i in range(start_r, min(end_r, len(self.all_ranges))):
                selected.append({
                    **self.all_ranges[i],
                    'priority': priority,
                    'strategy': 'custom_priorities',
                    'zone_priority': priority
                })
        
        # Сортируем по приоритету (высокий приоритет первым)
        selected.sort(key=lambda x: (-x['zone_priority'], x['range_number']))
        
        return {
            'strategy_name': 'Пользовательские приоритеты',
            'description': 'Диапазоны с заданными приоритетами',
            'priority_zones': priority_zones,
            'ranges': selected,
            'total_ranges': len(selected)
        }
    
    def compare_strategies(self):
        """
        Сравнивает разные стратегии
        """
        strategies = {
            'Последовательный': self.strategy_sequential(1, 20),
            'От середины': self.strategy_middle_out(20),
            'Сначала края': self.strategy_edges_first(20),
            'Шаг через 25': self.strategy_skip_pattern(25, 20),
            'Случайная выборка': self.strategy_random_sample(20, seed=42),
            'По квартилям': self.strategy_quartiles(5)
        }
        
        comparison = {
            'total_strategies': len(strategies),
            'strategies': {}
        }
        
        for name, strategy in strategies.items():
            comparison['strategies'][name] = {
                'description': strategy['description'],
                'total_ranges': strategy['total_ranges'],
                'first_range': strategy['ranges'][0]['range_number'] if strategy['ranges'] else None,
                'last_range': strategy['ranges'][-1]['range_number'] if strategy['ranges'] else None,
                'coverage': f"{(strategy['total_ranges'] / len(self.all_ranges)) * 100:.2f}%"
            }
        
        return comparison
    
    def export_strategy(self, strategy_result, output_file):
        """
        Экспортирует стратегию в JSON
        """
        with open(output_file, 'w') as f:
            json.dump(strategy_result, f, indent=2)
        
        return f"Стратегия экспортирована в {output_file}"
    
    def generate_work_plan(self, strategy_result, workers=1):
        """
        Генерирует план работы для воркеров
        """
        ranges = strategy_result['ranges']
        ranges_per_worker = len(ranges) // workers
        
        work_plan = {
            'strategy': strategy_result['strategy_name'],
            'total_workers': workers,
            'total_ranges': len(ranges),
            'ranges_per_worker': ranges_per_worker,
            'workers': []
        }
        
        for w in range(workers):
            start_idx = w * ranges_per_worker
            end_idx = (w + 1) * ranges_per_worker if w < workers - 1 else len(ranges)
            
            worker_ranges = ranges[start_idx:end_idx]
            
            work_plan['workers'].append({
                'worker_id': w + 1,
                'assigned_ranges': len(worker_ranges),
                'ranges': [r['range_number'] for r in worker_ranges],
                'first_range': worker_ranges[0]['range_number'] if worker_ranges else None,
                'last_range': worker_ranges[-1]['range_number'] if worker_ranges else None
            })
        
        return work_plan


def main():
    """Демонстрация стратегий поиска"""
    print("="*80)
    print("СТРАТЕГИЧЕСКОЕ ПЛАНИРОВАНИЕ ПОИСКА В PUZZLE 135")
    print("="*80)
    print()
    
    planner = KangarooStrategy()
    
    # Обзор всех стратегий
    print("📋 ДОСТУПНЫЕ СТРАТЕГИИ:")
    print("-"*80)
    
    strategies_list = [
        ("Sequential", "Последовательный поиск от начала"),
        ("Middle-Out", "От середины к краям"),
        ("Edges-First", "Сначала начало и конец"),
        ("Skip-Pattern", "Каждый N-й диапазон"),
        ("Random", "Случайная выборка"),
        ("Quartiles", "По квартилям"),
        ("Custom", "Пользовательские приоритеты")
    ]
    
    for i, (name, desc) in enumerate(strategies_list, 1):
        print(f"{i}. {name:15} - {desc}")
    
    # Пример 1: Последовательная стратегия
    print("\n" + "="*80)
    print("📌 ПРИМЕР 1: Последовательная стратегия")
    print("-"*80)
    
    seq = planner.strategy_sequential(1, 10)
    print(f"Стратегия: {seq['strategy_name']}")
    print(f"Описание: {seq['description']}")
    print(f"Диапазонов: {seq['total_ranges']}")
    print(f"\nПервые 3 диапазона:")
    for r in seq['ranges'][:3]:
        print(f"  #{r['range_number']}: {r['start_hex']} - {r['end_hex']}")
    
    # Пример 2: От середины
    print("\n" + "="*80)
    print("📌 ПРИМЕР 2: Стратегия от середины")
    print("-"*80)
    
    middle = planner.strategy_middle_out(10)
    print(f"Стратегия: {middle['strategy_name']}")
    print(f"Описание: {middle['description']}")
    print(f"Средний диапазон: #{middle['middle_range']}")
    print(f"Диапазонов: {middle['total_ranges']}")
    
    # Пример 3: Шаг через N
    print("\n" + "="*80)
    print("📌 ПРИМЕР 3: Стратегия с пропусками")
    print("-"*80)
    
    skip = planner.strategy_skip_pattern(skip=50, num_ranges=10)
    print(f"Стратегия: {skip['strategy_name']}")
    print(f"Описание: {skip['description']}")
    print(f"Покрытие: {skip['coverage_percentage']:.2f}%")
    print(f"Диапазонов: {skip['total_ranges']}")
    
    # Пример 4: Пользовательские приоритеты
    print("\n" + "="*80)
    print("📌 ПРИМЕР 4: Пользовательские приоритеты")
    print("-"*80)
    
    custom_zones = [
        {'start_range': 1, 'end_range': 50, 'priority': 10},      # Высокий приоритет
        {'start_range': 200, 'end_range': 250, 'priority': 7},    # Средний
        {'start_range': 450, 'end_range': 512, 'priority': 5}     # Низкий
    ]
    
    custom = planner.strategy_custom_priorities(custom_zones)
    print(f"Стратегия: {custom['strategy_name']}")
    print(f"Зон с приоритетами: {len(custom_zones)}")
    print(f"Всего диапазонов: {custom['total_ranges']}")
    print(f"\nТоп-5 по приоритету:")
    for r in custom['ranges'][:5]:
        print(f"  Приоритет {r['zone_priority']}: Диапазон #{r['range_number']}")
    
    # Сравнение стратегий
    print("\n" + "="*80)
    print("📊 СРАВНЕНИЕ СТРАТЕГИЙ:")
    print("-"*80)
    
    comparison = planner.compare_strategies()
    print(f"Сравниваемых стратегий: {comparison['total_strategies']}\n")
    
    for name, info in comparison['strategies'].items():
        print(f"{name}:")
        print(f"  Диапазонов: {info['total_ranges']}")
        print(f"  Первый: #{info['first_range']}, Последний: #{info['last_range']}")
        print(f"  Покрытие: {info['coverage']}")
        print()
    
    # План работы для воркеров
    print("="*80)
    print("👥 ПЛАН РАБОТЫ ДЛЯ 5 ВОРКЕРОВ:")
    print("-"*80)
    
    plan = planner.generate_work_plan(seq, workers=5)
    print(f"Стратегия: {plan['strategy']}")
    print(f"Воркеров: {plan['total_workers']}")
    print(f"Всего диапазонов: {plan['total_ranges']}")
    print(f"На воркера: ~{plan['ranges_per_worker']}")
    print()
    
    for worker in plan['workers']:
        print(f"Worker {worker['worker_id']}:")
        print(f"  Диапазонов: {worker['assigned_ranges']}")
        print(f"  Назначено: #{worker['first_range']} - #{worker['last_range']}")
    
    # Экспорт
    print("\n" + "="*80)
    print("💾 ЭКСПОРТ СТРАТЕГИЙ:")
    print("-"*80)
    
    planner.export_strategy(seq, 'strategy_sequential.json')
    planner.export_strategy(middle, 'strategy_middle_out.json')
    planner.export_strategy(custom, 'strategy_custom.json')
    
    print("✓ strategy_sequential.json")
    print("✓ strategy_middle_out.json")
    print("✓ strategy_custom.json")
    
    print("\n" + "="*80)
    print("✅ ГОТОВО!")
    print("="*80)
    print("\nВыберите подходящую стратегию и начинайте поиск!")
    print()


if __name__ == "__main__":
    main()
