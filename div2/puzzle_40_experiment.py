#!/usr/bin/env python3
"""
ЭКСПЕРИМЕНТ: Puzzle 40 → 30 бит
Тестовая версия для отработки методологии перед Puzzle 135
"""

import math
import json
from datetime import datetime


class Puzzle40Experiment:
    """Экспериментальный класс для Puzzle 40 с понижением до 30 бит"""
    
    def __init__(self):
        """Инициализация для Puzzle 40 (40 бит) → 30 бит"""
        # Puzzle 40: диапазон 2^39 до 2^40 - 1
        self.puzzle_bits = 40
        self.target_bits = 30
        
        self.puzzle_start = 2**39
        self.puzzle_end = 2**40 - 1
        
        self.target_range_size = 2**30
        
        # Информация о puzzle
        self.total_keys = self.puzzle_end - self.puzzle_start + 1
        
        # Публичный ключ для Puzzle 40 (пример)
        self.public_key = "0209C58240E50E3BA3F833A2CA8CADB5B1A37BE3F3D4C9E10B9F2F2F2F2F2F2F"
        
    def get_puzzle_info(self):
        """Получить информацию о пазле"""
        return {
            'puzzle_name': 'Puzzle 40 (Эксперимент)',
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
            'num_ranges_30bit': self.total_keys // self.target_range_size,
            'experiment_purpose': 'Тестирование методологии перед Puzzle 135'
        }
    
    def divide_to_30bit_ranges(self):
        """
        Делит диапазон 40 бит на части по 30 бит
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
                'is_full_30bit': (current_end - current_start) == self.target_range_size,
                'percentage_of_puzzle': ((current_end - current_start) / self.total_keys) * 100
            }
            
            ranges.append(range_info)
            current_start = current_end
            range_num += 1
        
        return ranges
    
    def calculate_kangaroo_params(self, range_size):
        """
        Рассчитывает параметры для алгоритма Кенгуру
        """
        sqrt_range = int(math.sqrt(range_size))
        
        params = {
            'range_size': range_size,
            'range_bits': range_size.bit_length(),
            'sqrt_operations': sqrt_range,
            'expected_operations': sqrt_range * 2,
            'jump_distance': max(sqrt_range // 100, 1000),
            'num_tame_kangaroos': max(1, sqrt_range // 1000000),
            'num_wild_kangaroos': max(1, sqrt_range // 1000000),
        }
        
        return params
    
    def estimate_search_time(self, range_size, keys_per_second):
        """
        Оценивает время поиска методом Кенгуру
        """
        params = self.calculate_kangaroo_params(range_size)
        operations = params['expected_operations']
        
        seconds = operations / keys_per_second
        minutes = seconds / 60
        hours = minutes / 60
        days = hours / 24
        
        return {
            'operations_needed': operations,
            'keys_per_second': keys_per_second,
            'seconds': seconds,
            'minutes': minutes,
            'hours': hours,
            'days': days,
            'human_readable': self._format_time(seconds, minutes, hours, days)
        }
    
    def _format_time(self, seconds, minutes, hours, days):
        """Форматирует время в читаемый вид"""
        if days >= 1:
            return f"{days:.2f} дней"
        elif hours >= 1:
            return f"{hours:.2f} часов"
        elif minutes >= 1:
            return f"{minutes:.2f} минут"
        else:
            return f"{seconds:.2f} секунд"
    
    def create_test_plan(self):
        """
        Создает план тестирования для эксперимента
        """
        ranges = self.divide_to_30bit_ranges()
        
        test_plan = {
            'experiment_name': 'Puzzle 40 → 30 бит',
            'objective': 'Тестирование методологии перед работой с Puzzle 135',
            'total_ranges': len(ranges),
            'recommended_test_ranges': min(4, len(ranges)),
            'phases': [
                {
                    'phase': 1,
                    'name': 'Быстрое тестирование',
                    'ranges_to_test': [1],
                    'purpose': 'Проверка работоспособности алгоритма',
                    'expected_time': 'Минуты - часы',
                    'gpu_needed': '1 GPU'
                },
                {
                    'phase': 2,
                    'name': 'Расширенное тестирование',
                    'ranges_to_test': [1, 2, 3, 4],
                    'purpose': 'Проверка стабильности и производительности',
                    'expected_time': 'Часы - дни',
                    'gpu_needed': '1-4 GPU'
                },
                {
                    'phase': 3,
                    'name': 'Полное покрытие',
                    'ranges_to_test': list(range(1, len(ranges) + 1)),
                    'purpose': 'Гарантированный поиск (если ключ в диапазоне)',
                    'expected_time': 'Дни - неделя',
                    'gpu_needed': '4-8 GPU'
                }
            ],
            'success_criteria': [
                'Алгоритм Кенгуру запускается без ошибок',
                'Скорость соответствует ожидаемой (MKey/s)',
                'Прогресс сохраняется и восстанавливается',
                'Найден тестовый ключ (если известен)'
            ]
        }
        
        return test_plan
    
    def generate_kangaroo_config(self, range_info, output_file):
        """
        Создает конфигурационный файл для Kangaroo
        """
        params = self.calculate_kangaroo_params(range_info['size'])
        
        config = f"""# Конфигурация Kangaroo для Puzzle 40 (Эксперимент)
# Диапазон {range_info['range_number']} из {range_info.get('total_ranges', '?')}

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
# Публичный ключ для Puzzle 40 (пример, замените на настоящий)
PublicKeyX = {self.public_key}
PublicKeyY = 0x0000000000000000000000000000000000000000000000000000000000000000

[Options]
SaveProgress = true
ProgressFile = progress_experiment_range_{range_info['range_number']}.txt
CheckpointInterval = 300
OutputFile = result_experiment_range_{range_info['range_number']}.txt

[Experiment]
Note = "Это тестовый эксперимент для отработки методологии"
PuzzleNumber = 40
TargetBits = 30
"""
        
        with open(output_file, 'w') as f:
            f.write(config)
        
        return f"Конфигурация сохранена в {output_file}"
    
    def compare_with_puzzle135(self):
        """
        Сравнение с Puzzle 135 для понимания масштаба
        """
        puzzle135_bits = 135
        puzzle135_target_bits = 125
        
        # Размеры
        size_40 = 2**40
        size_135 = 2**135
        
        # Диапазоны для поиска
        range_30 = 2**30
        range_125 = 2**125
        
        comparison = {
            'puzzle_40': {
                'bits': self.puzzle_bits,
                'target_bits': self.target_bits,
                'total_keys': self.total_keys,
                'num_ranges': self.total_keys // self.target_range_size,
                'range_size': self.target_range_size,
                'difficulty': 'Низкая (эксперимент)'
            },
            'puzzle_135': {
                'bits': puzzle135_bits,
                'target_bits': puzzle135_target_bits,
                'total_keys': 2**134,  # примерно
                'num_ranges': 512,
                'range_size': 2**125,
                'difficulty': 'Очень высокая'
            },
            'ratios': {
                'size_ratio': f"Puzzle 135 в {size_135 / size_40:,.0f} раз больше",
                'range_ratio': f"Диапазон 125-бит в {range_125 / range_30:,.0f} раз больше 30-бит",
                'time_multiplier': f"Примерно в {(range_125 / range_30) ** 0.5:,.0f} раз дольше"
            },
            'learning_value': 'Puzzle 40 идеален для обучения и тестирования методологии'
        }
        
        return comparison
    
    def export_experiment_data(self, output_dir='.'):
        """
        Экспортирует все данные эксперимента
        """
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        ranges = self.divide_to_30bit_ranges()
        test_plan = self.create_test_plan()
        comparison = self.compare_with_puzzle135()
        
        results = {'exported_files': []}
        
        # JSON со всеми диапазонами
        json_file = f"{output_dir}/puzzle40_experiment_ranges.json"
        with open(json_file, 'w') as f:
            json.dump({
                'experiment_info': self.get_puzzle_info(),
                'ranges': ranges,
                'test_plan': test_plan,
                'comparison_with_135': comparison
            }, f, indent=2)
        results['exported_files'].append(json_file)
        
        # Конфиги для всех диапазонов
        for r in ranges:
            r['total_ranges'] = len(ranges)
            config_file = f"{output_dir}/experiment_range_{r['range_number']}.conf"
            self.generate_kangaroo_config(r, config_file)
            results['exported_files'].append(config_file)
        
        # Текстовый отчет
        report_file = f"{output_dir}/puzzle40_experiment_report.txt"
        self._create_experiment_report(report_file, ranges, test_plan, comparison)
        results['exported_files'].append(report_file)
        
        return results
    
    def _create_experiment_report(self, filename, ranges, test_plan, comparison):
        """Создает текстовый отчет эксперимента"""
        with open(filename, 'w') as f:
            f.write("="*80 + "\n")
            f.write("ЭКСПЕРИМЕНТ: Puzzle 40 → 30 бит\n")
            f.write("Тестирование методологии для Puzzle 135\n")
            f.write("="*80 + "\n\n")
            
            f.write(f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            # Информация
            info = self.get_puzzle_info()
            f.write("ИНФОРМАЦИЯ О ЭКСПЕРИМЕНТЕ:\n")
            f.write("-"*80 + "\n")
            for key, value in info.items():
                f.write(f"{key:30}: {value}\n")
            
            f.write("\n" + "="*80 + "\n")
            f.write("ДИАПАЗОНЫ (30 БИТ):\n")
            f.write("="*80 + "\n\n")
            
            for r in ranges:
                f.write(f"Диапазон #{r['range_number']}:\n")
                f.write(f"  Начало: {r['start_hex']}\n")
                f.write(f"  Конец:  {r['end_hex']}\n")
                f.write(f"  Размер: {r['size_hex']} ({r['bits']} бит)\n")
                f.write(f"  Полный 30-бит: {'Да' if r['is_full_30bit'] else 'Нет'}\n\n")
            
            f.write("="*80 + "\n")
            f.write("ПЛАН ТЕСТИРОВАНИЯ:\n")
            f.write("="*80 + "\n\n")
            
            for phase in test_plan['phases']:
                f.write(f"Фаза {phase['phase']}: {phase['name']}\n")
                f.write(f"  Цель: {phase['purpose']}\n")
                f.write(f"  Диапазонов: {len(phase['ranges_to_test'])}\n")
                f.write(f"  Время: {phase['expected_time']}\n")
                f.write(f"  GPU: {phase['gpu_needed']}\n\n")
            
            f.write("="*80 + "\n")
            f.write("СРАВНЕНИЕ С PUZZLE 135:\n")
            f.write("="*80 + "\n\n")
            
            f.write(f"Puzzle 40 (эксперимент):\n")
            for key, value in comparison['puzzle_40'].items():
                f.write(f"  {key}: {value}\n")
            
            f.write(f"\nPuzzle 135 (целевой):\n")
            for key, value in comparison['puzzle_135'].items():
                f.write(f"  {key}: {value}\n")
            
            f.write(f"\nСоотношения:\n")
            for key, value in comparison['ratios'].items():
                f.write(f"  {value}\n")


def main():
    """Демонстрация эксперимента"""
    print("="*80)
    print("ЭКСПЕРИМЕНТ: Puzzle 40 → 30 бит")
    print("Тестирование методологии перед Puzzle 135")
    print("="*80)
    print()
    
    # Инициализация
    experiment = Puzzle40Experiment()
    
    # Информация
    print("📊 ИНФОРМАЦИЯ О ЭКСПЕРИМЕНТЕ:")
    print("-"*80)
    info = experiment.get_puzzle_info()
    print(f"Puzzle:                {info['puzzle_name']}")
    print(f"Исходная битность:     {info['original_bits']} бит")
    print(f"Целевая битность:      {info['target_bits']} бит")
    print(f"Понижение на:          {info['bit_reduction']} бит")
    print(f"Диапазон:              {info['start_hex']} - {info['end_hex']}")
    print(f"Всего ключей:          {info['total_keys_formatted']}")
    print(f"Количество частей:     {info['num_ranges_30bit']}")
    
    # Деление
    print("\n" + "="*80)
    print("🔪 ДЕЛЕНИЕ НА 30-БИТНЫЕ ДИАПАЗОНЫ:")
    print("-"*80)
    
    ranges = experiment.divide_to_30bit_ranges()
    print(f"Создано диапазонов: {len(ranges)}")
    print(f"\nВсе диапазоны:")
    
    for r in ranges:
        status = "✓ Полный" if r['is_full_30bit'] else "⚠ Частичный"
        print(f"\n  Диапазон #{r['range_number']} {status}")
        print(f"    {r['start_hex']} - {r['end_hex']}")
        print(f"    Размер: {r['size']:,} ({r['bits']} бит)")
    
    # Время поиска
    print("\n" + "="*80)
    print("⏱️  ОЦЕНКА ВРЕМЕНИ ПОИСКА (для одного 30-бит диапазона):")
    print("-"*80)
    
    speeds = {
        '10 MKey/s (CPU)': 10_000_000,
        '100 MKey/s (GPU слабая)': 100_000_000,
        '1 GKey/s (GPU средняя)': 1_000_000_000,
        '10 GKey/s (GPU мощная)': 10_000_000_000,
    }
    
    for name, speed in speeds.items():
        estimate = experiment.estimate_search_time(2**30, speed)
        print(f"{name:30}: {estimate['human_readable']}")
    
    # План тестирования
    print("\n" + "="*80)
    print("📋 ПЛАН ТЕСТИРОВАНИЯ:")
    print("-"*80)
    
    test_plan = experiment.create_test_plan()
    print(f"Цель: {test_plan['objective']}")
    print(f"Всего диапазонов: {test_plan['total_ranges']}")
    print(f"Рекомендуется протестировать: {test_plan['recommended_test_ranges']}\n")
    
    for phase in test_plan['phases']:
        print(f"Фаза {phase['phase']}: {phase['name']}")
        print(f"  Диапазонов: {len(phase['ranges_to_test'])}")
        print(f"  Цель: {phase['purpose']}")
        print(f"  Время: {phase['expected_time']}")
        print(f"  GPU: {phase['gpu_needed']}")
        print()
    
    # Сравнение с Puzzle 135
    print("="*80)
    print("🔬 СРАВНЕНИЕ С PUZZLE 135:")
    print("-"*80)
    
    comparison = experiment.compare_with_puzzle135()
    
    print("\nPuzzle 40 (эксперимент):")
    p40 = comparison['puzzle_40']
    print(f"  Биты: {p40['bits']} → {p40['target_bits']}")
    print(f"  Диапазонов: {p40['num_ranges']}")
    print(f"  Сложность: {p40['difficulty']}")
    
    print("\nPuzzle 135 (целевой):")
    p135 = comparison['puzzle_135']
    print(f"  Биты: {p135['bits']} → {p135['target_bits']}")
    print(f"  Диапазонов: {p135['num_ranges']}")
    print(f"  Сложность: {p135['difficulty']}")
    
    print("\nСоотношения:")
    for value in comparison['ratios'].values():
        print(f"  • {value}")
    
    print(f"\n💡 {comparison['learning_value']}")
    
    # Экспорт
    print("\n" + "="*80)
    print("💾 ЭКСПОРТ ДАННЫХ ЭКСПЕРИМЕНТА:")
    print("-"*80)
    
    results = experiment.export_experiment_data('.')
    print(f"Экспортировано файлов: {len(results['exported_files'])}")
    for f in results['exported_files']:
        print(f"  ✓ {f}")
    
    print("\n" + "="*80)
    print("✅ ЭКСПЕРИМЕНТ ГОТОВ К ЗАПУСКУ!")
    print("="*80)
    print("\nСледующие шаги:")
    print("  1. Изучите файл puzzle40_experiment_report.txt")
    print("  2. Настройте Kangaroo с конфигами experiment_range_*.conf")
    print("  3. Запустите Фазу 1 (диапазон 1) для тестирования")
    print("  4. При успехе - переходите к Puzzle 135")
    print()
    print("💡 Это БЫСТРЫЙ эксперимент - результаты за минуты/часы!")
    print()


if __name__ == "__main__":
    main()
