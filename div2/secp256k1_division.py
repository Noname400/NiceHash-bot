#!/usr/bin/env python3
"""
Алгоритм деления диапазонов secp256k1 с условиями
"""

class Secp256k1Division:
    """Класс для деления диапазонов secp256k1"""
    
    # Параметры кривой secp256k1
    N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
    
    def __init__(self, start_range, end_range):
        """
        Инициализация диапазона
        :param start_range: Начало диапазона (int или hex string)
        :param end_range: Конец диапазона (int или hex string)
        """
        self.start = self._to_int(start_range)
        self.end = self._to_int(end_range)
        
        if self.start >= self.end:
            raise ValueError("Начало диапазона должно быть меньше конца")
        if self.end > self.N:
            raise ValueError("Диапазон выходит за пределы secp256k1")
    
    def _to_int(self, value):
        """Конвертация значения в int"""
        if isinstance(value, str):
            if value.startswith('0x'):
                return int(value, 16)
            return int(value, 16)
        return int(value)
    
    def divide_by_parts(self, num_parts):
        """
        Делит диапазон на равные части
        :param num_parts: Количество частей
        :return: Список кортежей (start, end) для каждой части
        """
        if num_parts <= 0:
            raise ValueError("Количество частей должно быть больше 0")
        
        total_range = self.end - self.start
        part_size = total_range // num_parts
        
        parts = []
        current_start = self.start
        
        for i in range(num_parts):
            if i == num_parts - 1:
                # Последняя часть включает остаток
                current_end = self.end
            else:
                current_end = current_start + part_size
            
            parts.append({
                'part_number': i + 1,
                'start': current_start,
                'end': current_end,
                'start_hex': hex(current_start),
                'end_hex': hex(current_end),
                'size': current_end - current_start
            })
            
            current_start = current_end
        
        return parts
    
    def divide_with_conditions(self, conditions):
        """
        Делит диапазон с учетом условий
        :param conditions: Словарь с условиями деления
            - min_part_size: Минимальный размер части
            - max_part_size: Максимальный размер части
            - custom_breakpoints: Список точек разделения
        :return: Список частей диапазона
        """
        parts = []
        
        # Если заданы кастомные точки разделения
        if 'custom_breakpoints' in conditions:
            breakpoints = sorted([self.start] + conditions['custom_breakpoints'] + [self.end])
            
            for i in range(len(breakpoints) - 1):
                start = breakpoints[i]
                end = breakpoints[i + 1]
                
                parts.append({
                    'part_number': i + 1,
                    'start': start,
                    'end': end,
                    'start_hex': hex(start),
                    'end_hex': hex(end),
                    'size': end - start
                })
        
        # Деление с учетом максимального размера части
        elif 'max_part_size' in conditions:
            max_size = conditions['max_part_size']
            current_start = self.start
            part_num = 1
            
            while current_start < self.end:
                current_end = min(current_start + max_size, self.end)
                
                parts.append({
                    'part_number': part_num,
                    'start': current_start,
                    'end': current_end,
                    'start_hex': hex(current_start),
                    'end_hex': hex(current_end),
                    'size': current_end - current_start
                })
                
                current_start = current_end
                part_num += 1
        
        return parts
    
    def divide_by_bits(self, bits_per_part):
        """
        Делит диапазон по количеству бит
        :param bits_per_part: Количество бит на часть
        :return: Список частей
        """
        part_size = 2 ** bits_per_part
        num_parts = (self.end - self.start + part_size - 1) // part_size
        
        parts = []
        current_start = self.start
        
        for i in range(num_parts):
            current_end = min(current_start + part_size, self.end)
            
            parts.append({
                'part_number': i + 1,
                'start': current_start,
                'end': current_end,
                'start_hex': hex(current_start),
                'end_hex': hex(current_end),
                'size': current_end - current_start,
                'bits': bits_per_part
            })
            
            current_start = current_end
        
        return parts
    
    def get_middle_point(self):
        """Возвращает среднюю точку диапазона"""
        middle = (self.start + self.end) // 2
        return {
            'decimal': middle,
            'hex': hex(middle),
            'binary': bin(middle)
        }
    
    def get_range_info(self):
        """Возвращает информацию о диапазоне"""
        total_size = self.end - self.start
        bits = total_size.bit_length()
        
        return {
            'start': self.start,
            'start_hex': hex(self.start),
            'end': self.end,
            'end_hex': hex(self.end),
            'total_size': total_size,
            'total_size_hex': hex(total_size),
            'bits': bits,
            'percentage_of_secp256k1': (total_size / self.N) * 100
        }


def main():
    """Пример использования"""
    print("=== Алгоритм деления secp256k1 ===\n")
    
    # Пример 1: Деление диапазона на 4 части
    print("Пример 1: Деление диапазона на 4 части")
    start = 0x1000000000000000
    end = 0x2000000000000000
    
    divider = Secp256k1Division(start, end)
    
    print(f"\nИнформация о диапазоне:")
    info = divider.get_range_info()
    for key, value in info.items():
        print(f"  {key}: {value}")
    
    print(f"\nДеление на 4 части:")
    parts = divider.divide_by_parts(4)
    for part in parts:
        print(f"\nЧасть {part['part_number']}:")
        print(f"  Начало: {part['start_hex']}")
        print(f"  Конец:  {part['end_hex']}")
        print(f"  Размер: {part['size']} ({hex(part['size'])})")
    
    # Пример 2: Деление с условием максимального размера
    print("\n" + "="*50)
    print("Пример 2: Деление с максимальным размером части")
    conditions = {
        'max_part_size': 0x100000000000000  # Максимум на часть
    }
    
    parts = divider.divide_with_conditions(conditions)
    print(f"\nКоличество частей: {len(parts)}")
    for part in parts[:3]:  # Показываем первые 3
        print(f"\nЧасть {part['part_number']}:")
        print(f"  {part['start_hex']} - {part['end_hex']}")
    
    # Пример 3: Средняя точка
    print("\n" + "="*50)
    print("Пример 3: Средняя точка диапазона")
    middle = divider.get_middle_point()
    print(f"\nСредняя точка:")
    print(f"  Hex: {middle['hex']}")
    print(f"  Dec: {middle['decimal']}")
    
    # Пример 4: Деление по битам
    print("\n" + "="*50)
    print("Пример 4: Деление по 40 бит на часть")
    parts = divider.divide_by_bits(40)
    print(f"\nКоличество частей: {len(parts)}")
    for part in parts[:3]:
        print(f"\nЧасть {part['part_number']}:")
        print(f"  {part['start_hex']} - {part['end_hex']}")
        print(f"  Размер: {part['size']} ({part['bits']} бит)")


if __name__ == "__main__":
    main()
