#!/usr/bin/env python3
"""
Специализированный алгоритм для Puzzle 135
Понижение битности с 135 до 125 бит для использования алгоритма Кенгуру
"""

import math
from advanced_division import AdvancedDivision
from utils import DivisionAnalyzer


class Puzzle135Kangaroo:
    """Класс для работы с Puzzle 135 и подготовки диапазонов для Kangaroo"""
    
    def __init__(self):
        """Инициализация для Puzzle 135 (135 бит)"""
        # Puzzle 135: диапазон 2^134 до 2^135 - 1
        self.puzzle_bits = 135
        self.target_bits = 125
        
        self.puzzle_start = 2**134
        self.puzzle_end = 2**135 - 1
        
        self.target_range_size = 2**125
        
        # Информация о puzzle
        self.total_keys = self.puzzle_end - self.puzzle_start + 1
        
    def get_puzzle_info(self):
        """Получить информацию о пазле"""
        return {
            'puzzle_name': 'Puzzle 135',
            'original_bits': self.puzzle_bits,
            'target_bits': self.target_bits,
            'bit_reduction': self.puzzle_bits - self.target_bits,
            'start': self.puzzle_start,
            'end': self.puzzle_end,
            'start_hex': hex(self.puzzle_start),
            'end_hex': hex(self.puzzle_end),
            'total_keys': self.total_keys,
            'total_keys_formatted': f"{self.total_keys:,}",
            'target_range_size': self.target_range_size,
            'target_range_size_hex': hex(self.target_range_size),
            'num_ranges_125bit': self.total_keys // self.target_range_size
        }
    
    def divide_to_125bit_ranges(self):
        """
        Делит диапазон 135 бит на части по 125 бит
        Каждая часть оптимальна для алгоритма Кенгуру
        """
        ranges = []
        current_start = self.puzzle_start
        range_num = 1
        
        while current_start < self.puzzle_end:
            current_end = min(current_start + self.target_range_size, self.puzzle_end)
            
            range_info = {
                'range_number': range_num,
                'start': current_start,
                'end': current_end,
                'start_hex': hex(current_start),
                'end_hex': hex(current_end),
                'size': current_end - current_start,
                'size_hex': hex(current_end - current_start),
                'bits': (current_end - current_start).bit_length(),
                'is_full_125bit': (current_end - current_start) == self.target_range_size,
                'percentage_of_puzzle': ((current_end - current_start) / self.total_keys) * 100
            }
            
            ranges.append(range_info)
            current_start = current_end
            range_num += 1
        
        return ranges
    
    def calculate_kangaroo_params(self, range_size):
        """
        Рассчитывает оптимальные параметры для алгоритма Кенгуру
        :param range_size: Размер диапазона для поиска
        :return: Словарь с параметрами
        """
        # Для Pollard's Kangaroo оптимальное количество операций ~ sqrt(N)
        sqrt_range = int(math.sqrt(range_size))
        
        # Оптимальные параметры
        params = {
            'range_size': range_size,
            'range_bits': range_size.bit_length(),
            'sqrt_operations': sqrt_range,
            'expected_operations': sqrt_range * 2,  # Примерно 2*sqrt(N)
            'jump_distance': sqrt_range // 100,  # Примерный размер прыжка
            'num_tame_kangaroos': max(1, sqrt_range // 1000000),  # Прирученные кенгуру
            'num_wild_kangaroos': max(1, sqrt_range // 1000000),  # Дикие кенгуру
        }
        
        return params
    
    def estimate_search_time(self, range_size, keys_per_second):
        """
        Оценивает время поиска методом Кенгуру
        :param range_size: Размер диапазона
        :param keys_per_second: Скорость проверки (операций в секунду)
        :return: Оценки времени
        """
        params = self.calculate_kangaroo_params(range_size)
        operations = params['expected_operations']
        
        seconds = operations / keys_per_second
        minutes = seconds / 60
        hours = minutes / 60
        days = hours / 24
        months = days / 30.44
        years = days / 365.25
        
        return {
            'operations_needed': operations,
            'keys_per_second': keys_per_second,
            'seconds': seconds,
            'minutes': minutes,
            'hours': hours,
            'days': days,
            'months': months,
            'years': years,
            'human_readable': self._format_time(years, months, days, hours)
        }
    
    def _format_time(self, years, months, days, hours):
        """Форматирует время в читаемый вид"""
        if years >= 1:
            return f"{years:.2f} лет"
        elif months >= 1:
            return f"{months:.2f} месяцев"
        elif days >= 1:
            return f"{days:.2f} дней"
        elif hours >= 1:
            return f"{hours:.2f} часов"
        else:
            return f"{hours*60:.2f} минут"
    
    def create_kangaroo_config(self, range_info, output_file):
        """
        Создает конфигурационный файл для Kangaroo
        :param range_info: Информация о диапазоне
        :param output_file: Файл для сохранения
        """
        params = self.calculate_kangaroo_params(range_info['size'])
        
        config = f"""# Конфигурация Kangaroo для Puzzle 135
# Диапазон {range_info['range_number']}

[Range]
Start = {range_info['start_hex']}
End = {range_info['end_hex']}
Size = {range_info['size_hex']}
Bits = {range_info['bits']}

[Parameters]
ExpectedOperations = {params['expected_operations']}
JumpDistance = {params['jump_distance']}
TameKangaroos = {params['num_tame_kangaroos']}
WildKangaroos = {params['num_wild_kangaroos']}

[Target]
# Здесь должен быть публичный ключ для поиска
PublicKeyX = 0x0000000000000000000000000000000000000000000000000000000000000000
PublicKeyY = 0x0000000000000000000000000000000000000000000000000000000000000000

[Options]
SaveProgress = true
ProgressFile = progress_range_{range_info['range_number']}.txt
CheckpointInterval = 3600
"""
        
        with open(output_file, 'w') as f:
            f.write(config)
        
        return f"Конфигурация сохранена в {output_file}"
    
    def analyze_optimal_ranges(self):
        """
        Анализирует и предлагает оптимальные диапазоны для поиска
        :return: Список диапазонов с рекомендациями
        """
        ranges = self.divide_to_125bit_ranges()
        
        analyzed_ranges = []
        
        for r in ranges:
            params = self.calculate_kangaroo_params(r['size'])
            
            # Оценка сложности (чем меньше, тем лучше)
            difficulty = params['expected_operations']
            
            # Оценка времени для разных скоростей
            time_1gkeys = self.estimate_search_time(r['size'], 1_000_000_000)
            time_10gkeys = self.estimate_search_time(r['size'], 10_000_000_000)
            
            analyzed = {
                **r,
                'kangaroo_params': params,
                'difficulty_score': difficulty,
                'time_1gkeys_per_sec': time_1gkeys['human_readable'],
                'time_10gkeys_per_sec': time_10gkeys['human_readable'],
                'recommended': r['is_full_125bit']  # Полные 125-бит диапазоны предпочтительнее
            }
            
            analyzed_ranges.append(analyzed)
        
        # Сортируем по сложности (самые простые первыми)
        analyzed_ranges.sort(key=lambda x: x['difficulty_score'])
        
        return analyzed_ranges
    
    def export_all_ranges(self, output_dir='.'):
        """
        Экспортирует все диапазоны с конфигурациями
        :param output_dir: Директория для сохранения
        """
        import json
        import os
        
        ranges = self.divide_to_125bit_ranges()
        analyzed = self.analyze_optimal_ranges()
        
        # Создаем директорию если нужно
        os.makedirs(output_dir, exist_ok=True)
        
        results = {
            'exported_files': []
        }
        
        # JSON со всеми диапазонами
        json_file = f"{output_dir}/puzzle135_all_ranges.json"
        with open(json_file, 'w') as f:
            json.dump({
                'puzzle_info': self.get_puzzle_info(),
                'ranges': ranges,
                'analyzed': analyzed
            }, f, indent=2)
        results['exported_files'].append(json_file)
        
        # Создаем отдельные конфиги для каждого диапазона
        for i, r in enumerate(ranges[:5], 1):  # Первые 5 для примера
            config_file = f"{output_dir}/kangaroo_range_{r['range_number']}.conf"
            self.create_kangaroo_config(r, config_file)
            results['exported_files'].append(config_file)
        
        # Сводный текстовый файл
        summary_file = f"{output_dir}/puzzle135_summary.txt"
        self._create_summary_file(summary_file, analyzed)
        results['exported_files'].append(summary_file)
        
        return results


    def _create_summary_file(self, filename, analyzed_ranges):
        """Создает сводный файл с анализом"""
        with open(filename, 'w') as f:
            f.write("="*80 + "\n")
            f.write("АНАЛИЗ PUZZLE 135: Понижение с 135 до 125 бит для Kangaroo\n")
            f.write("="*80 + "\n\n")
            
            info = self.get_puzzle_info()
            f.write("ИНФОРМАЦИЯ О PUZZLE:\n")
            f.write("-"*80 + "\n")
            for key, value in info.items():
                f.write(f"{key:30}: {value}\n")
            
            f.write("\n" + "="*80 + "\n")
            f.write("АНАЛИЗ ДИАПАЗОНОВ (125 БИТ):\n")
            f.write("="*80 + "\n\n")
            
            for r in analyzed_ranges[:10]:  # Первые 10
                f.write(f"Диапазон #{r['range_number']}:\n")
                f.write(f"  Начало: {r['start_hex']}\n")
                f.write(f"  Конец:  {r['end_hex']}\n")
                f.write(f"  Биты:   {r['bits']}\n")
                f.write(f"  Полный 125-бит: {'Да' if r['is_full_125bit'] else 'Нет'}\n")
                f.write(f"  Время (1 GKey/s): {r['time_1gkeys_per_sec']}\n")
                f.write(f"  Время (10 GKey/s): {r['time_10gkeys_per_sec']}\n")
                f.write(f"  Рекомендуется: {'★ Да' if r['recommended'] else 'Нет'}\n")
                f.write("\n")


def main():
    """Демонстрация работы с Puzzle 135"""
    print("="*80)
    print("PUZZLE 135: Понижение битности с 135 до 125 для алгоритма Кенгуру")
    print("="*80)
    print()
    
    # Инициализация
    puzzle = Puzzle135Kangaroo()
    
    # Информация о puzzle
    print("📊 ИНФОРМАЦИЯ О PUZZLE 135:")
    print("-"*80)
    info = puzzle.get_puzzle_info()
    print(f"Исходная битность:     {info['original_bits']} бит")
    print(f"Целевая битность:      {info['target_bits']} бит")
    print(f"Понижение на:          {info['bit_reduction']} бит")
    print(f"Диапазон:              {info['start_hex']}")
    print(f"                       {info['end_hex']}")
    print(f"Всего ключей:          {info['total_keys_formatted']}")
    print(f"Размер 125-бит части:  {info['target_range_size_hex']}")
    print(f"Количество частей:     {info['num_ranges_125bit']}")
    
    # Деление на 125-битные диапазоны
    print("\n" + "="*80)
    print("🔪 ДЕЛЕНИЕ НА 125-БИТНЫЕ ДИАПАЗОНЫ:")
    print("-"*80)
    
    ranges = puzzle.divide_to_125bit_ranges()
    print(f"Создано диапазонов: {len(ranges)}")
    print(f"\nПервые 5 диапазонов:")
    
    for r in ranges[:5]:
        status = "✓ Полный" if r['is_full_125bit'] else "⚠ Частичный"
        print(f"\n  Диапазон #{r['range_number']} {status}")
        print(f"    {r['start_hex']}")
        print(f"    {r['end_hex']}")
        print(f"    Биты: {r['bits']}, Размер: {r['size_hex']}")
    
    # Параметры Кенгуру
    print("\n" + "="*80)
    print("🦘 ПАРАМЕТРЫ АЛГОРИТМА КЕНГУРУ:")
    print("-"*80)
    
    params = puzzle.calculate_kangaroo_params(2**125)
    print(f"Размер диапазона:          {params['range_bits']} бит")
    print(f"Ожидаемые операции:        {params['expected_operations']:,}")
    print(f"Расстояние прыжка:         {params['jump_distance']:,}")
    print(f"Прирученных кенгуру:       {params['num_tame_kangaroos']:,}")
    print(f"Диких кенгуру:             {params['num_wild_kangaroos']:,}")
    
    # Оценка времени
    print("\n" + "="*80)
    print("⏱️  ОЦЕНКА ВРЕМЕНИ ПОИСКА (для одного 125-бит диапазона):")
    print("-"*80)
    
    speeds = {
        '100 MKey/s (GPU слабая)': 100_000_000,
        '1 GKey/s (GPU средняя)': 1_000_000_000,
        '10 GKey/s (GPU мощная)': 10_000_000_000,
        '100 GKey/s (кластер GPU)': 100_000_000_000,
    }
    
    for name, speed in speeds.items():
        estimate = puzzle.estimate_search_time(2**125, speed)
        print(f"{name:30}: {estimate['human_readable']}")
    
    # Анализ оптимальных диапазонов
    print("\n" + "="*80)
    print("🎯 АНАЛИЗ ОПТИМАЛЬНЫХ ДИАПАЗОНОВ:")
    print("-"*80)
    
    analyzed = puzzle.analyze_optimal_ranges()
    print(f"Проанализировано диапазонов: {len(analyzed)}")
    print(f"Рекомендованных для поиска: {sum(1 for r in analyzed if r['recommended'])}")
    
    print("\nТоп-3 рекомендуемых диапазона:")
    for i, r in enumerate(analyzed[:3], 1):
        marker = "★" if r['recommended'] else " "
        print(f"\n  {marker} #{i}. Диапазон {r['range_number']}")
        print(f"      Биты: {r['bits']}")
        print(f"      Время (1 GKey/s): {r['time_1gkeys_per_sec']}")
        print(f"      Время (10 GKey/s): {r['time_10gkeys_per_sec']}")
    
    # Экспорт
    print("\n" + "="*80)
    print("💾 ЭКСПОРТ РЕЗУЛЬТАТОВ:")
    print("-"*80)
    
    results = puzzle.export_all_ranges('.')
    print(f"Экспортировано файлов: {len(results['exported_files'])}")
    for f in results['exported_files']:
        print(f"  ✓ {f}")
    
    print("\n" + "="*80)
    print("✅ ГОТОВО!")
    print("="*80)
    print("\nСледующие шаги:")
    print("  1. Изучите файл puzzle135_summary.txt")
    print("  2. Просмотрите JSON с диапазонами")
    print("  3. Используйте конфиги для Kangaroo")
    print("  4. Выберите оптимальный диапазон для поиска")
    print()


if __name__ == "__main__":
    main()
