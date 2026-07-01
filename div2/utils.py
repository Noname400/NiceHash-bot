#!/usr/bin/env python3
"""
Утилиты для анализа и визуализации деления secp256k1
"""

import json
from datetime import datetime


class DivisionAnalyzer:
    """Анализатор результатов деления"""
    
    @staticmethod
    def analyze_parts(parts):
        """
        Анализирует список частей
        :param parts: Список частей для анализа
        :return: Словарь со статистикой
        """
        if not parts:
            return {"error": "Нет частей для анализа"}
        
        sizes = [part['size'] for part in parts]
        
        stats = {
            'total_parts': len(parts),
            'min_size': min(sizes),
            'max_size': max(sizes),
            'avg_size': sum(sizes) // len(sizes),
            'total_coverage': sum(sizes),
            'min_size_hex': hex(min(sizes)),
            'max_size_hex': hex(max(sizes)),
            'avg_size_hex': hex(sum(sizes) // len(sizes)),
            'size_variance': max(sizes) - min(sizes),
            'is_balanced': (max(sizes) - min(sizes)) < (sum(sizes) // len(sizes) * 0.1)
        }
        
        return stats
    
    @staticmethod
    def compare_divisions(division1, division2, name1="Метод 1", name2="Метод 2"):
        """
        Сравнивает два метода деления
        :param division1: Первый набор частей
        :param division2: Второй набор частей
        :param name1: Название первого метода
        :param name2: Название второго метода
        :return: Сравнительный отчет
        """
        stats1 = DivisionAnalyzer.analyze_parts(division1)
        stats2 = DivisionAnalyzer.analyze_parts(division2)
        
        comparison = {
            'method1': {
                'name': name1,
                'stats': stats1
            },
            'method2': {
                'name': name2,
                'stats': stats2
            },
            'comparison': {
                'parts_difference': stats2['total_parts'] - stats1['total_parts'],
                'avg_size_difference': stats2['avg_size'] - stats1['avg_size'],
                'better_balanced': name1 if stats1['is_balanced'] else name2,
                'fewer_parts': name1 if stats1['total_parts'] < stats2['total_parts'] else name2
            }
        }
        
        return comparison
    
    @staticmethod
    def print_comparison(comparison):
        """Печатает результаты сравнения"""
        print("=== Сравнение методов деления ===\n")
        
        print(f"{comparison['method1']['name']}:")
        for key, value in comparison['method1']['stats'].items():
            print(f"  {key}: {value}")
        
        print(f"\n{comparison['method2']['name']}:")
        for key, value in comparison['method2']['stats'].items():
            print(f"  {key}: {value}")
        
        print("\nСравнение:")
        for key, value in comparison['comparison'].items():
            print(f"  {key}: {value}")
    
    @staticmethod
    def validate_coverage(parts, expected_start, expected_end):
        """
        Проверяет полноту покрытия диапазона
        :param parts: Список частей
        :param expected_start: Ожидаемое начало
        :param expected_end: Ожидаемый конец
        :return: Результат валидации
        """
        if not parts:
            return {'valid': False, 'error': 'Нет частей'}
        
        # Сортируем по началу
        sorted_parts = sorted(parts, key=lambda x: x['start'])
        
        # Проверяем начало
        if sorted_parts[0]['start'] != expected_start:
            return {
                'valid': False,
                'error': f"Начало не совпадает: {hex(sorted_parts[0]['start'])} != {hex(expected_start)}"
            }
        
        # Проверяем конец
        if sorted_parts[-1]['end'] != expected_end:
            return {
                'valid': False,
                'error': f"Конец не совпадает: {hex(sorted_parts[-1]['end'])} != {hex(expected_end)}"
            }
        
        # Проверяем gaps и overlaps
        gaps = []
        overlaps = []
        
        for i in range(len(sorted_parts) - 1):
            current_end = sorted_parts[i]['end']
            next_start = sorted_parts[i + 1]['start']
            
            if current_end < next_start:
                gaps.append({
                    'between': f"Часть {i+1} и Часть {i+2}",
                    'gap_start': hex(current_end),
                    'gap_end': hex(next_start),
                    'gap_size': next_start - current_end
                })
            elif current_end > next_start:
                overlaps.append({
                    'between': f"Часть {i+1} и Часть {i+2}",
                    'overlap_start': hex(next_start),
                    'overlap_end': hex(current_end),
                    'overlap_size': current_end - next_start
                })
        
        return {
            'valid': len(gaps) == 0 and len(overlaps) == 0,
            'gaps': gaps,
            'overlaps': overlaps,
            'total_parts': len(parts),
            'coverage': sum(part['size'] for part in parts)
        }


class DivisionExporter:
    """Экспортер результатов деления в различные форматы"""
    
    @staticmethod
    def to_csv(parts, filename):
        """Экспорт в CSV"""
        with open(filename, 'w') as f:
            # Заголовок
            headers = ['part_number', 'start_hex', 'end_hex', 'start_dec', 'end_dec', 'size']
            f.write(','.join(headers) + '\n')
            
            # Данные
            for part in parts:
                row = [
                    str(part.get('part_number', '')),
                    part['start_hex'],
                    part['end_hex'],
                    str(part['start']),
                    str(part['end']),
                    str(part['size'])
                ]
                f.write(','.join(row) + '\n')
        
        return f"Экспортировано в {filename}"
    
    @staticmethod
    def to_txt(parts, filename):
        """Экспорт в текстовый формат"""
        with open(filename, 'w') as f:
            f.write("=== Результаты деления secp256k1 ===\n\n")
            f.write(f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Всего частей: {len(parts)}\n\n")
            
            for part in parts:
                f.write(f"Часть {part.get('part_number', '?')}:\n")
                f.write(f"  Начало (hex): {part['start_hex']}\n")
                f.write(f"  Конец (hex):  {part['end_hex']}\n")
                f.write(f"  Размер:       {part['size']} ({hex(part['size'])})\n")
                
                # Дополнительные поля
                for key, value in part.items():
                    if key not in ['part_number', 'start', 'end', 'start_hex', 'end_hex', 'size']:
                        f.write(f"  {key}: {value}\n")
                
                f.write("\n")
        
        return f"Экспортировано в {filename}"
    
    @staticmethod
    def to_python_list(parts, filename):
        """Экспорт как Python список"""
        with open(filename, 'w') as f:
            f.write("# Список диапазонов secp256k1\n")
            f.write("# Сгенерировано: " + datetime.now().strftime('%Y-%m-%d %H:%M:%S') + "\n\n")
            f.write("ranges = [\n")
            
            for part in parts:
                f.write(f"    ({part['start']}, {part['end']}),  # {part['start_hex']} - {part['end_hex']}\n")
            
            f.write("]\n")
        
        return f"Экспортировано в {filename}"


def main():
    """Примеры использования утилит"""
    from advanced_division import AdvancedDivision
    
    print("=== Утилиты анализа деления ===\n")
    
    # Создаем тестовые деления
    start = 0x10000000000000000
    end = 0x20000000000000000
    
    divider = AdvancedDivision(start, end)
    
    # Метод 1: Равномерное деление
    parts1 = divider.divide_by_parts(10)
    
    # Метод 2: Экспоненциальное деление
    parts2 = divider.divide_exponential(2**40, 2)
    
    # Анализ
    print("Анализ метода 1 (равномерное деление):")
    stats1 = DivisionAnalyzer.analyze_parts(parts1)
    for key, value in stats1.items():
        print(f"  {key}: {value}")
    
    print("\n" + "="*50)
    print("Анализ метода 2 (экспоненциальное):")
    stats2 = DivisionAnalyzer.analyze_parts(parts2)
    for key, value in stats2.items():
        print(f"  {key}: {value}")
    
    # Сравнение
    print("\n" + "="*50)
    comparison = DivisionAnalyzer.compare_divisions(
        parts1, parts2, 
        "Равномерное", "Экспоненциальное"
    )
    DivisionAnalyzer.print_comparison(comparison)
    
    # Валидация
    print("\n" + "="*50)
    print("Валидация покрытия:")
    validation = DivisionAnalyzer.validate_coverage(parts1, start, end)
    print(f"  Валидно: {validation['valid']}")
    print(f"  Всего частей: {validation['total_parts']}")
    print(f"  Покрытие: {validation['coverage']}")
    
    if validation['gaps']:
        print(f"  Пробелы: {len(validation['gaps'])}")
    if validation['overlaps']:
        print(f"  Пересечения: {len(validation['overlaps'])}")
    
    # Экспорт
    print("\n" + "="*50)
    print("Экспорт результатов:")
    print("  " + DivisionExporter.to_csv(parts1, 'parts_equal.csv'))
    print("  " + DivisionExporter.to_txt(parts1, 'parts_equal.txt'))
    print("  " + DivisionExporter.to_python_list(parts1, 'parts_equal.py'))
    
    print("\nГотово! Все файлы созданы.")


if __name__ == "__main__":
    main()
