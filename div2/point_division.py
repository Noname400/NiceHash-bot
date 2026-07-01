#!/usr/bin/env python3
"""
Метод деления публичной точки для понижения битности приватного ключа

Идея:
- Есть публичный ключ K = k·G, где k - приватный ключ в 135 битах
- Делим точку K на 2: получаем K/2 и (K-G)/2 (для четного/нечетного k)
- Один из результатов - публичный ключ для (k/2) или ((k-1)/2), который в 134 битах
- Повторяем 10 раз => 2^10 = 1024 кандидатов, один из них - в 125 битах!

Затем запускаем Kangaroo на 1024 ключах в 125-битном диапазоне.
"""


# ═══════════════════════════════════════════════════════════════════════════
# Параметры кривой secp256k1
# ═══════════════════════════════════════════════════════════════════════════

# Простое поле
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F

# Порядок группы (простое число)
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141

# Генератор G
GX = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
GY = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
G = (GX, GY)

# Точка на бесконечности
INF = None


# ═══════════════════════════════════════════════════════════════════════════
# Арифметика на эллиптической кривой secp256k1
# ═══════════════════════════════════════════════════════════════════════════

def inverse_mod(a, m):
    """Модульное обращение через расширенный алгоритм Евклида"""
    if a < 0:
        a = a % m
    g, x, _ = extended_gcd(a, m)
    if g != 1:
        raise ValueError("Обратного элемента не существует")
    return x % m


def extended_gcd(a, b):
    """Расширенный алгоритм Евклида"""
    if a == 0:
        return b, 0, 1
    g, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return g, x, y


def point_add(P1, P2):
    """Сложение двух точек на secp256k1"""
    if P1 is INF:
        return P2
    if P2 is INF:
        return P1
    
    x1, y1 = P1
    x2, y2 = P2
    
    if x1 == x2:
        if y1 == y2:
            return point_double(P1)
        else:
            return INF
    
    slope = ((y2 - y1) * inverse_mod(x2 - x1, P)) % P
    x3 = (slope * slope - x1 - x2) % P
    y3 = (slope * (x1 - x3) - y1) % P
    
    return (x3, y3)


def point_double(P1):
    """Удвоение точки на secp256k1"""
    if P1 is INF:
        return INF
    
    x1, y1 = P1
    
    if y1 == 0:
        return INF
    
    slope = ((3 * x1 * x1) * inverse_mod(2 * y1, P)) % P
    x3 = (slope * slope - 2 * x1) % P
    y3 = (slope * (x1 - x3) - y1) % P
    
    return (x3, y3)


def point_negate(P1):
    """Отрицание точки: -P = (x, -y)"""
    if P1 is INF:
        return INF
    x, y = P1
    return (x, (-y) % P)


def point_subtract(P1, P2):
    """Вычитание точек: P1 - P2 = P1 + (-P2)"""
    return point_add(P1, point_negate(P2))


def scalar_mult(k, P1):
    """Умножение точки на скаляр (double-and-add)"""
    if k == 0 or P1 is INF:
        return INF
    if k < 0:
        return scalar_mult(-k, point_negate(P1))
    
    result = INF
    addend = P1
    
    while k:
        if k & 1:
            result = point_add(result, addend)
        addend = point_double(addend)
        k >>= 1
    
    return result


# ═══════════════════════════════════════════════════════════════════════════
# Деление точки на 2 (ключевая операция)
# ═══════════════════════════════════════════════════════════════════════════

# Модульное обращение 2 в поле N (порядок группы)
# Это (N+1)/2, потому что N нечетное
INV_2 = (N + 1) // 2


def divide_point_by_2(K):
    """
    Возвращает точку K/2 в предположении, что приватный ключ k чётный
    Реально: возвращает точку с приватным ключом k * inv(2) mod N
    """
    return scalar_mult(INV_2, K)


def divide_odd_point_by_2(K):
    """
    Возвращает точку (K - G)/2 в предположении, что приватный ключ k нечётный
    То есть возвращает точку с приватным ключом (k-1) * inv(2) mod N
    """
    K_minus_G = point_subtract(K, G)
    return scalar_mult(INV_2, K_minus_G)


def divide_point_both_ways(K):
    """
    Возвращает ОБА варианта деления точки на 2:
    - "even": K/2 (правильно, если k чётное)
    - "odd": (K-G)/2 (правильно, если k нечётное)
    
    Один из них имеет приватный ключ на 1 бит меньше.
    """
    K_even = divide_point_by_2(K)
    K_odd = divide_odd_point_by_2(K)
    return {'even': K_even, 'odd': K_odd}


# ═══════════════════════════════════════════════════════════════════════════
# Генерация всех кандидатов для понижения битности
# ═══════════════════════════════════════════════════════════════════════════

def generate_candidates(public_key, bit_reduction):
    """
    Генерирует все 2^bit_reduction кандидатов публичных ключей
    после понижения битности на bit_reduction
    
    :param public_key: Исходный публичный ключ (x, y)
    :param bit_reduction: На сколько бит понижаем (для 135->125 это 10)
    :return: Список из 2^bit_reduction точек
    """
    # Начинаем с одного ключа
    candidates = [public_key]
    
    # На каждом шаге удваиваем количество кандидатов
    for step in range(bit_reduction):
        new_candidates = []
        for K in candidates:
            results = divide_point_both_ways(K)
            new_candidates.append(results['even'])
            new_candidates.append(results['odd'])
        candidates = new_candidates
        print(f"  Шаг {step+1}/{bit_reduction}: {len(candidates)} кандидатов")
    
    return candidates


def generate_candidates_with_paths(public_key, bit_reduction):
    """
    Генерирует кандидатов вместе с "путем" (последовательностью even/odd)
    По пути можно потом восстановить исходный приватный ключ
    """
    # Каждый элемент: (точка, путь_битов)
    # Путь - это последовательность 0 (even) и 1 (odd)
    candidates = [(public_key, [])]
    
    for step in range(bit_reduction):
        new_candidates = []
        for K, path in candidates:
            results = divide_point_both_ways(K)
            new_candidates.append((results['even'], path + [0]))
            new_candidates.append((results['odd'], path + [1]))
        candidates = new_candidates
        print(f"  Шаг {step+1}/{bit_reduction}: {len(candidates)} кандидатов")
    
    return candidates


def recover_original_key(found_key, path, bit_reduction):
    """
    Восстанавливает исходный приватный ключ по найденному ключу и пути
    
    Если путь [b_1, b_2, ..., b_n] (первый бит - самое первое деление):
    k = 2^n * found_key + sum(b_i * 2^(i-1)) ... нет, надо аккуратнее
    
    Логика деления:
    - Шаг 1: k -> k' = k/2 (если b_1=0) или k' = (k-1)/2 (если b_1=1)
      То есть k = 2*k' + b_1
    - Шаг 2: k' -> k'' аналогично, k' = 2*k'' + b_2
      Значит k = 2*(2*k'' + b_2) + b_1 = 4*k'' + 2*b_2 + b_1
    - Шаг n: k = 2^n * k_final + sum(b_i * 2^(i-1))
    """
    k = found_key
    for i in range(bit_reduction - 1, -1, -1):
        k = 2 * k + path[i]
    return k


# ═══════════════════════════════════════════════════════════════════════════
# Проверка и валидация
# ═══════════════════════════════════════════════════════════════════════════

def verify_candidates_theory(private_key, bit_reduction):
    """
    Проверяет теорию на известном приватном ключе:
    1. Вычисляет публичный ключ
    2. Генерирует всех кандидатов
    3. Проверяет, что один из них соответствует k / 2^bit_reduction (с округлением)
    """
    print(f"\n{'='*70}")
    print(f"ПРОВЕРКА ТЕОРИИ")
    print(f"{'='*70}")
    print(f"Исходный приватный ключ: {hex(private_key)}")
    print(f"Битность: {private_key.bit_length()} бит")
    
    # Вычисляем публичный ключ
    K = scalar_mult(private_key, G)
    print(f"Публичный ключ X: {hex(K[0])[:32]}...")
    
    # Генерируем кандидатов
    print(f"\nГенерация 2^{bit_reduction} = {2**bit_reduction} кандидатов...")
    candidates = generate_candidates_with_paths(K, bit_reduction)
    
    # Вычисляем ожидаемого "победителя"
    # После деления k на 2^bit_reduction (правильные варианты каждый раз)
    # мы должны получить приватный ключ, соответствующий одному из кандидатов
    
    # Симулируем "правильные" деления
    k = private_key
    expected_path = []
    for _ in range(bit_reduction):
        if k % 2 == 0:
            k = k // 2
            expected_path.append(0)
        else:
            k = (k - 1) // 2
            expected_path.append(1)
    
    expected_final_key = k
    expected_K = scalar_mult(expected_final_key, G)
    
    print(f"\nОжидаемый финальный приватный ключ: {hex(expected_final_key)}")
    print(f"Битность после деления: {expected_final_key.bit_length()} бит")
    print(f"Путь (правильные ветки): {expected_path}")
    
    # Ищем этого кандидата в списке
    found = False
    for K_cand, path in candidates:
        if K_cand == expected_K:
            print(f"\n✓ НАЙДЕН! Кандидат с путем {path}")
            
            # Восстанавливаем исходный ключ
            recovered = recover_original_key(expected_final_key, path, bit_reduction)
            print(f"Восстановленный исходный ключ: {hex(recovered)}")
            print(f"Исходный ключ:                 {hex(private_key)}")
            print(f"Совпадение: {'✓ ДА' if recovered == private_key else '✗ НЕТ'}")
            found = True
            break
    
    if not found:
        print("\n✗ ОШИБКА: кандидат не найден!")
    
    return found


# ═══════════════════════════════════════════════════════════════════════════
# Демонстрация
# ═══════════════════════════════════════════════════════════════════════════

def demo():
    """Демонстрация работы метода на маленьком примере"""
    print("="*70)
    print("МЕТОД ДЕЛЕНИЯ ТОЧКИ: понижение битности приватного ключа")
    print("="*70)
    
    print(f"\nПараметры secp256k1:")
    print(f"  N = {hex(N)}")
    print(f"  inv(2) mod N = {hex(INV_2)[:40]}...")
    
    print(f"\nЛогика:")
    print(f"  Если K = k·G, то:")
    print(f"    K/2   = (k·inv(2))·G  — правильно, если k чётное")
    print(f"    (K-G)/2 = ((k-1)·inv(2))·G — правильно, если k нечётное")
    print(f"")
    print(f"  За 1 деление получаем 2 варианта.")
    print(f"  За n делений получаем 2^n вариантов.")
    print(f"  Один из них — правильный ключ на n бит меньше.")
    
    # Проверка на маленьком примере
    print("\n" + "="*70)
    print("ПРИМЕР 1: маленький ключ (20 бит), понижение до 15 бит")
    print("="*70)
    
    # Известный приватный ключ (20 бит)
    test_key = 0xABCDE  # 20 бит
    verify_candidates_theory(test_key, bit_reduction=5)
    
    # Другой пример
    print("\n" + "="*70)
    print("ПРИМЕР 2: ключ 30 бит, понижение до 25 бит")
    print("="*70)
    
    test_key2 = 0x2ABCDEF1  # 30 бит
    verify_candidates_theory(test_key2, bit_reduction=5)


if __name__ == "__main__":
    demo()
