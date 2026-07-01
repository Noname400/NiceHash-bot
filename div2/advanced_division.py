#!/usr/bin/env python3
"""
Продвинутый алгоритм деления secp256k1 с комплексными условиями
"""

from secp256k1_division import Secp256k1Division
import json


class AdvancedDivision(Secp256k1Division):
    """Расширенный класс с дополнительными условиями деления"""
    
    def divide_with_priority(self, priority_zones):
        """
        Делит диапазон с приоритетными зонами
        :param priority_zones: Список зон с приоритетами
            [{'start': int, 'end': int, 'priority': int, 'parts': int}, ...]
        :return: Список частей с приоритетами
        """
        parts = []
        all_zones = []
        
        # Собираем все зоны
        for zone in priority_zones:
            zone_start = max(zone['start'], self.start)
            zone_end = min(zone['end'], self.end)
            
            if zone_start < zone_end:
                all_zones.append({
                    'start': zone_start,
                    'end': zone_end,
                    'priority': zone.get('priority', 1),
                    'parts': zone.get('parts', 1)
                })
        
        # Сортируем зоны по началу
        all_zones.sort(key=lambda x: x['start'])
        
        # Обрабатываем каждую зону
        for zone in all_zones:
            zone_divider = Secp256k1Division(zone['start'], zone['end'])
            zone_parts = zone_divider.divide_by_parts(zone['parts'])
            
            for part in zone_parts:
                part['priority'] = zone['priority']
                parts.append(part)
        
        return parts
    
    def divide_balanced(self, num_workers):
        """
        Делит диапазон равномерно для нескольких воркеров
        :param num_workers: Количество воркеров
        :return: Список заданий для каждого воркера
        """
        parts = self.divide_by_parts(num_workers)
        
        workers = []
        for i, part in enumerate(parts):
            workers.append({
                'worker_id': i + 1,
                'start': part['start'],
                'end': part['end'],
                'start_hex': part['start_hex'],
                'end_hex': part['end_hex'],
                'size': part['size'],
                'estimated_keys': part['size']
            })
        
        return workers
    
    def divide_exponential(self, base_size, growth_factor=2):
        """
        Делит диапазон с экспоненциальным ростом
        :param base_size: Базовый размер первой части
        :param growth_factor: Коэффициент роста
        :return: Список частей
        """
        parts = []
        current_start = self.start
        current_size = base_size
        part_num = 1
        
        while current_start < self.end:
            current_end = min(current_start + current_size, self.end)
            
            parts.append({
                'part_number': part_num,
                'start': current_start,
                'end': current_end,
                'start_hex': hex(current_start),
                'end_hex': hex(current_end),
                'size': current_end - current_start,
                'growth_stage': part_num
            })
            
            current_start = current_end
            current_size = int(current_size * growth_factor)
            part_num += 1
        
        return parts
    
    def divide_by_pattern(self, pattern_type='fibonacci'):
        """
        Делит диапазон по математическому паттерну
        :param pattern_type: Тип паттерна ('fibonacci', 'prime', 'powers_of_2')
        :return: Список частей
        """
        if pattern_type == 'fibonacci':
            return self._divide_fibonacci()
        elif pattern_type == 'powers_of_2':
            return self._divide_powers_of_2()
        else:
            raise ValueError(f"Неизвестный паттерн: {pattern_type}")
    
    def _divide_fibonacci(self):
        """Деление по числам Фибоначчи"""
        parts = []
        fib_a, fib_b = 1, 1
        current_start = self.start
        total_range = self.end - self.start
        part_num = 1
        
        # Находим подходящий масштаб для чисел Фибоначчи
        scale = total_range // 100
        
        while current_start < self.end and part_num < 50:
            part_size = min(fib_a * scale, self.end - current_start)
            if part_size == 0:
                break
            
            current_end = current_start + part_size
            
            parts.append({
                'part_number': part_num,
                'start': current_start,
                'end': current_end,
                'start_hex': hex(current_start),
                'end_hex': hex(current_end),
                'size': current_end - current_start,
                'fibonacci_number': fib_a
            })
            
            current_start = current_end
            fib_a, fib_b = fib_b, fib_a + fib_b
            part_num += 1
        
        return parts
    
    def _divide_powers_of_2(self):
        """Деление по степеням двойки"""
        parts = []
        power = 20  # Начинаем с 2^20
        current_start = self.start
        part_num = 1
        
        while current_start < self.end and power <= 60:
            part_size = 2 ** power
            current_end = min(current_start + part_size, self.end)
            
            parts.append({
                'part_number': part_num,
                'start': current_start,
                'end': current_end,
                'start_hex': hex(current_start),
                'end_hex': hex(current_end),
                'size': current_end - current_start,
                'power_of_2': power
            })
            
            current_start = current_end
            power += 1
            part_num += 1
        
        return parts
    
    def divide_adaptive(self, target_size, tolerance=0.1):
        """
        Адаптивное деление с целевым размером и допуском
        :param target_size: Целевой размер части
        :param tolerance: Допустимое отклонение (0.1 = 10%)
        :return: Список частей
        """
        parts = []
        current_start = self.start
        part_num = 1
        
        min_size = int(target_size * (1 - tolerance))
        max_size = int(target_size * (1 + tolerance))
        
        while current_start < self.end:
            remaining = self.end - current_start
            
            if remaining <= max_size:
                # Последняя часть
                current_end = self.end
            else:
                # Стараемся приблизиться к целевому размеру
                current_end = current_start + target_size
            
            parts.append({
                'part_number': part_num,
                'start': current_start,
                'end': current_end,
                'start_hex': hex(current_start),
                'end_hex': hex(current_end),
                'size': current_end - current_start,
                'within_tolerance': min_size <= (current_end - current_start) <= max_size
            })
            
            current_start = current_end
            part_num += 1
        
        return parts
    
    def export_parts_json(self, parts, filename):
        """Экспорт частей в JSON"""
        # Конвертируем в JSON-совместимый формат
        json_parts = []
        for part in parts:
            json_part = {}
            for key, value in part.items():
                if isinstance(value, int) and value > 1e15:
                    json_part[key] = str(value)
                else:
                    json_part[key] = value
            json_parts.append(json_part)
        
        with open(filename, 'w') as f:
            json.dump(json_parts, f, indent=2)
        
        return f"Экспортировано {len(parts)} частей в {filename}"


def main():
    """Примеры использования продвинутых функций"""
    print("=== Продвинутое деление secp256k1 ===\n")
    
    # Инициализация
    start = 0x20000000000000000
    end = 0x40000000000000000
    
    divider = AdvancedDivision(start, end)
    
    # Пример 1: Деление с приоритетными зонами
    print("Пример 1: Деление с приоритетами")
    priority_zones = [
        {'start': 0x20000000000000000, 'end': 0x25000000000000000, 'priority': 1, 'parts': 2},
        {'start': 0x25000000000000000, 'end': 0x30000000000000000, 'priority': 5, 'parts': 8},
        {'start': 0x30000000000000000, 'end': 0x40000000000000000, 'priority': 2, 'parts': 4}
    ]
    
    parts = divider.divide_with_priority(priority_zones)
    print(f"Создано {len(parts)} частей с разными приоритетами")
    
    for part in parts[:5]:
        print(f"  Часть {part['part_number']}: Приоритет {part['priority']} - {part['start_hex']} до {part['end_hex']}")
    
    # Пример 2: Балансировка для воркеров
    print("\n" + "="*50)
    print("Пример 2: Балансировка для 8 воркеров")
    workers = divider.divide_balanced(8)
    
    for worker in workers[:4]:
        print(f"\nВоркер {worker['worker_id']}:")
        print(f"  Диапазон: {worker['start_hex']} - {worker['end_hex']}")
        print(f"  Ключей: ~{worker['estimated_keys']:,}")
    
    # Пример 3: Экспоненциальное деление
    print("\n" + "="*50)
    print("Пример 3: Экспоненциальное деление")
    parts = divider.divide_exponential(base_size=2**40, growth_factor=2)
    print(f"Создано {len(parts)} частей с экспоненциальным ростом")
    
    for part in parts[:5]:
        print(f"  Стадия {part['growth_stage']}: размер {hex(part['size'])}")
    
    # Пример 4: Деление по степеням двойки
    print("\n" + "="*50)
    print("Пример 4: Деление по степеням двойки")
    parts = divider.divide_by_pattern('powers_of_2')
    print(f"Создано {len(parts)} частей")
    
    for part in parts[:5]:
        print(f"  2^{part['power_of_2']}: {part['start_hex']} - {part['end_hex']}")
    
    # Пример 5: Адаптивное деление
    print("\n" + "="*50)
    print("Пример 5: Адаптивное деление с целевым размером")
    target = 0x1000000000000000
    parts = divider.divide_adaptive(target, tolerance=0.15)
    print(f"Создано {len(parts)} частей с целевым размером {hex(target)}")
    
    for part in parts[:3]:
        status = "✓" if part['within_tolerance'] else "✗"
        print(f"  {status} Часть {part['part_number']}: размер {hex(part['size'])}")
    
    # Экспорт в JSON
    print("\n" + "="*50)
    print("Экспорт результатов...")
    result = divider.export_parts_json(parts, 'division_result.json')
    print(result)


if __name__ == "__main__":
    main()
