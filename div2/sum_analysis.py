#!/usr/bin/env python3
"""
АНАЛИЗ: Что даёт сложение всех 2^n кандидатов?

Гипотеза пользователя: сумма даст что-то среднее, скорее всего чётное.
Проверяем математически на приватных ключах.
"""

from point_division import (
    N, INV_2, G, scalar_mult, point_add, generate_candidates_with_paths
)


def analyze_sum_of_candidates(private_key, bit_reduction):
    """
    Анализирует сумму всех 2^bit_reduction кандидатов
    Работаем с приватными ключами (математика та же, что и с публичными)
    """
    print(f"\n{'='*72}")
    print(f"АНАЛИЗ СУММЫ КАНДИДАТОВ")
    print(f"{'='*72}")
    print(f"Исходный приватный ключ k = {hex(private_key)}")
    print(f"Битность k: {private_key.bit_length()} бит")
    print(f"Понижение на {bit_reduction} бит → {2**bit_reduction} кандидатов")
    
    # Генерируем все кандидаты (приватные ключи)
    # Формула: k_r = (k - r) * I^n mod N, где r = 0, 1, ..., 2^n - 1
    n = bit_reduction
    I_n = pow(INV_2, n, N)  # inv(2)^n mod N
    
    candidates = []
    for r in range(2**n):
        k_r = ((private_key - r) * I_n) % N
        candidates.append((r, k_r))
    
    # Сумма всех кандидатов
    total_sum = sum(k for r, k in candidates) % N
    
    print(f"\n📊 Проверка формулы: Σ k_r = k - (2^n - 1) · I mod N")
    
    # Ожидаемая сумма по формуле
    expected_sum = (private_key - (2**n - 1) * INV_2) % N
    
    print(f"\nФактическая сумма:   {hex(total_sum)}")
    print(f"Ожидаемая по формуле: {hex(expected_sum)}")
    print(f"Совпадение: {'✓ ДА' if total_sum == expected_sum else '✗ НЕТ'}")
    
    # Среднее
    avg = (total_sum * pow(2**n, -1, N)) % N
    
    print(f"\n📊 Среднее значение (Σ / 2^n):")
    print(f"   avg = {hex(avg)}")
    print(f"   битность: {avg.bit_length()} бит")
    
    # Проверка "чётности"
    print(f"\n📊 Чётность:")
    print(f"   Сумма чётная? {total_sum % 2 == 0}")
    print(f"   Среднее чётное? {avg % 2 == 0}")
    
    # Ключевой вопрос: помогает ли это найти k?
    print(f"\n🔍 КЛЮЧЕВОЙ ВОПРОС: помогает ли это найти k?")
    
    # Сумма = k - C, где C = (2^n - 1) * I mod N
    C = ((2**n - 1) * INV_2) % N
    print(f"\n   C = (2^n - 1) · I mod N = {hex(C)}")
    print(f"   Битность C: {C.bit_length()} бит")
    
    # Получить k из суммы:
    recovered_k = (total_sum + C) % N
    print(f"\n   k = сумма + C mod N = {hex(recovered_k)}")
    print(f"   Совпадает с исходным k? {'✓ ДА' if recovered_k == private_key else '✗ НЕТ'}")
    
    # Битность
    print(f"\n💡 ВЫВОД:")
    print(f"   Исходный k:       {private_key.bit_length()} бит")
    print(f"   Сумма (~ k - C):  {total_sum.bit_length()} бит (не меньше!)")
    print(f"   Среднее:          {avg.bit_length()} бит (не меньше!)")
    print(f"")
    print(f"   Сумма — это просто K, сдвинутый на известную константу C.")
    print(f"   Битность НЕ уменьшается — мы всё ещё в 256-битном поле mod N.")
    print(f"   Найти k из суммы так же сложно, как найти k напрямую.")
    
    return {
        'sum': total_sum,
        'average': avg,
        'C': C,
        'recovered_k': recovered_k,
        'matches': recovered_k == private_key
    }


def demonstrate_with_public_keys(private_key, bit_reduction):
    """
    Проверяет то же самое с публичными ключами (складываем точки)
    """
    print(f"\n{'='*72}")
    print(f"ПРОВЕРКА С ПУБЛИЧНЫМИ КЛЮЧАМИ (складываем точки)")
    print(f"{'='*72}")
    
    # Публичный ключ
    K = scalar_mult(private_key, G)
    print(f"K = k · G, x = {hex(K[0])[:30]}...")
    
    # Генерируем 2^bit_reduction публичных кандидатов
    print(f"\nГенерация {2**bit_reduction} кандидатов (публичных точек)...")
    candidates = generate_candidates_with_paths(K, bit_reduction)
    
    # Складываем все точки
    print(f"Складываем {len(candidates)} точек на кривой...")
    total_point = None
    for K_cand, path in candidates:
        total_point = point_add(total_point, K_cand)
    
    # Ожидаемая точка: (k - C) · G
    C = ((2**bit_reduction - 1) * INV_2) % N
    expected_point = scalar_mult((private_key - C) % N, G)
    
    print(f"\nСумма точек:      x = {hex(total_point[0])[:30]}...")
    print(f"Ожидаемая точка:  x = {hex(expected_point[0])[:30]}...")
    print(f"Совпадение: {'✓ ДА' if total_point == expected_point else '✗ НЕТ'}")
    
    print(f"\n💡 То же самое: сумма точек = K - C·G")
    print(f"   Мы получаем публичный ключ, сдвинутый на C·G — не помогает.")


def show_key_insight():
    """Показывает главный вывод"""
    print(f"\n{'='*72}")
    print(f"🎯 ГЛАВНЫЙ ВЫВОД")
    print(f"{'='*72}")
    print("""
Красивая формула:
    
    Σ (все 2^n кандидатов) = k - (2^n - 1) · I mod N
    
Это точный математический результат. Но:
    
    ❌ Результат не короче по битам (всё ещё mod N, т.е. 256-бит)
    ❌ Мы всё ещё имеем задачу дискретного логарифма
    ❌ "Среднее" в mod N не имеет геометрического смысла
    
Проблема в модулярной арифметике:
    
    В обычной арифметике: сумма 1024 чисел из [0, 2^n] лежит в [0, 1024·2^n]
    В mod N: сумма "заворачивается" — может быть любой в [0, N)
    
Значит, "среднее" НЕ даёт "середину" — оно даёт случайное на вид число.

═══════════════════════════════════════════════════════════════════════

🔬 Почему сложение работает как оно работает?

Каждый кандидат k_r = (k - r) · I^n mod N, где r пробегает [0, 2^n - 1].
Это АФФИННОЕ преобразование r: линейная функция от r по mod N.

Сумма линейных функций даёт снова линейную функцию:
    Σ k_r = 2^n · k · I^n  -  I^n · Σ r
          = k · (2·I)^n  -  I^n · (2^n · (2^n-1) / 2)
          = k · 1  -  I · (2^n - 1)
          = k - (2^n - 1) · I mod N

Т.е. сумма — это просто k, сдвинутый на константу.
    """)


def try_smaller_example():
    """Простой пример: делим 8-бит ключ до 4-бит"""
    print(f"\n{'='*72}")
    print(f"🧪 ПРОСТОЙ ПРИМЕР: k = 0xAB (8 бит) → понижение на 4 бита")
    print(f"{'='*72}")
    
    k = 0xAB  # 171, битность 8
    n = 4
    
    print(f"\nk = {k} = {hex(k)} = {bin(k)}")
    
    I_n = pow(INV_2, n, N)
    
    print(f"\nВсе 2^{n} = 16 кандидатов (только первые 8 показаны):")
    print(f"{'r':>4} | {'k_r (первые биты)':>40}")
    print(f"{'-'*4}-+-{'-'*40}")
    
    candidates_k = []
    for r in range(2**n):
        k_r = ((k - r) * I_n) % N
        candidates_k.append(k_r)
        if r < 8:
            print(f"{r:>4} | {hex(k_r)[:40]}...")
    
    # Один из них - это k / 16 округлённое = 171 / 16 = 10 = 0xA (при правильном пути)
    # Найдём правильный r: k mod 2^n = 171 mod 16 = 11
    correct_r = k % (2**n)
    correct_k = (k - correct_r) // (2**n)
    
    print(f"\nПравильный r = k mod 2^{n} = {correct_r}")
    print(f"Правильный k_final = k // 2^{n} = {correct_k} (это {correct_k.bit_length()} бит)")
    print(f"Кандидат при r={correct_r}: {hex(candidates_k[correct_r])[:20]}...")
    print(f"Он же как маленькое число: {candidates_k[correct_r] if candidates_k[correct_r] < 2**32 else 'слишком большой'}")
    
    # Проверка
    assert candidates_k[correct_r] == correct_k, "Ошибка!"
    print(f"✓ Правильный кандидат — это действительно k/16 = {correct_k}")
    
    # Сумма
    total = sum(candidates_k) % N
    C = ((2**n - 1) * INV_2) % N
    print(f"\nСумма всех 16 кандидатов: {hex(total)[:30]}...")
    print(f"Восстановленный k = сумма + C = {(total + C) % N} (ожидалось {k})")
    print(f"Совпадает: {'✓' if (total + C) % N == k else '✗'}")


if __name__ == "__main__":
    print("╔" + "═"*70 + "╗")
    print("║" + " "*20 + "АНАЛИЗ СУММЫ КАНДИДАТОВ" + " "*27 + "║")
    print("║" + " "*10 + "Проверяем гипотезу пользователя математически" + " "*15 + "║")
    print("╚" + "═"*70 + "╝")
    
    # Простой пример для понимания
    try_smaller_example()
    
    # Анализ на приватных ключах
    print("\n" + "="*72)
    print("АНАЛИЗ 1: приватный ключ 20 бит, понижение на 10")
    print("="*72)
    analyze_sum_of_candidates(0xABCDE, bit_reduction=10)
    
    # Проверка с публичными ключами (это долго!)
    print("\n" + "="*72)
    print("АНАЛИЗ 2: проверяем с публичными ключами (5 бит, чтобы быстро)")
    print("="*72)
    demonstrate_with_public_keys(0xABCDE, bit_reduction=5)
    
    # Финальные выводы
    show_key_insight()
