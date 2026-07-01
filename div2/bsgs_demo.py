#!/usr/bin/env python3
"""
BSGS (Baby-step Giant-step) — то, что предложил пользователь!
Реализация на маленьком примере для демонстрации.

Идея:
1. Precompute хешмап всех j·G для j ∈ [0, M) — "baby steps"
2. Для цели K пробуем a·M·G и вычитаем — "giant steps"
3. Если K - a·M·G есть в хешмапе как j·G, то k = a·M + j
"""

import time
from point_division import N, G, scalar_mult, point_add, point_subtract


def bsgs_solve(K, k_min, k_max, M):
    """
    BSGS алгоритм: находит k такое, что k·G = K и k ∈ [k_min, k_max)
    
    :param K: публичный ключ цели (x, y)
    :param k_min: нижняя граница поиска
    :param k_max: верхняя граница поиска
    :param M: размер хешмапа (примерно √(range))
    :return: приватный ключ k или None
    """
    print(f"\n{'='*70}")
    print(f"BSGS: поиск k ∈ [{k_min}, {k_max})")
    print(f"{'='*70}")
    
    range_size = k_max - k_min
    num_giant_steps = (range_size + M - 1) // M  # ceil
    
    print(f"Размер диапазона:     {range_size:,} = 2^{range_size.bit_length()-1}")
    print(f"Baby steps (M):       {M:,} = 2^{M.bit_length()-1}")
    print(f"Giant steps (~N/M):   {num_giant_steps:,}")
    print(f"Общая работа:         ~{M + num_giant_steps:,} операций")
    print(f"Прямой Kangaroo:      ~{int(range_size**0.5):,} операций (для сравнения)")
    
    # Baby steps: precompute хешмап
    print(f"\n📦 Строим хешмап из {M:,} baby steps...")
    t0 = time.time()
    
    baby_map = {}
    current = None  # 0·G = INF
    for j in range(M):
        if current is None:
            baby_map[None] = 0
        else:
            # Используем только x-координату как ключ (компактно)
            baby_map[current[0]] = j
        # current = j·G, следующий будет (j+1)·G
        if current is None:
            current = G
        else:
            current = point_add(current, G)
    
    t1 = time.time()
    print(f"   Готово за {t1-t0:.3f} сек")
    print(f"   Размер хешмапа: {len(baby_map):,} записей")
    
    # Giant steps: считаем M·G, потом ищем K - k_min·G - a·M·G в хешмапе
    print(f"\n🔍 Ищем K через giant steps...")
    t0 = time.time()
    
    # Начинаем с K - k_min·G (сдвинули к 0)
    K_shifted = point_subtract(K, scalar_mult(k_min, G))
    
    # M·G — шаг giant step
    MG = scalar_mult(M, G)
    
    # Ищем K_shifted - a·M·G = j·G → a·M + j = k - k_min
    current_diff = K_shifted
    for a in range(num_giant_steps):
        # Проверяем: current_diff в хешмапе?
        if current_diff is None:
            key = None
        else:
            key = current_diff[0]
        
        if key in baby_map:
            j = baby_map[key]
            k = k_min + a * M + j
            t1 = time.time()
            print(f"   ✅ НАЙДЕНО! на giant step {a}, baby step {j}")
            print(f"   Время: {t1-t0:.3f} сек")
            print(f"   k = {k_min} + {a}·{M} + {j} = {k} = {hex(k)}")
            
            # Проверяем
            K_check = scalar_mult(k, G)
            if K_check == K:
                print(f"   ✓ Проверка: k·G совпадает с K")
                return k
            else:
                print(f"   ✗ Проверка не прошла (возможно ложное совпадение x-координаты)")
        
        # Следующий giant step: вычитаем M·G
        current_diff = point_subtract(current_diff, MG)
    
    t1 = time.time()
    print(f"   ✗ Не найдено (за {t1-t0:.3f} сек)")
    return None


def demo_small():
    """Демонстрация на маленьком примере — 20-битный ключ"""
    print("╔" + "═"*68 + "╗")
    print("║  ДЕМО BSGS: 20-битный ключ, хешмап 2^10 = 1024 записей" + " "*14 + "║")
    print("╚" + "═"*68 + "╝")
    
    # Секретный 20-битный ключ (симулируем Puzzle 20)
    secret_k = 0xB5A97  # 745,111
    
    print(f"\n🎯 Секретный ключ (мы его 'не знаем'): k = {hex(secret_k)} = {secret_k}")
    print(f"   Битность: {secret_k.bit_length()} бит")
    
    # Вычисляем публичный
    print(f"\n🔑 Вычисляем публичный ключ K = k · G...")
    K = scalar_mult(secret_k, G)
    print(f"   K.x = {hex(K[0])[:40]}...")
    
    # Теперь "забываем" k и ищем через BSGS
    k_min = 2**19  # начало диапазона Puzzle 20
    k_max = 2**20  # конец
    M = 2**10      # размер хешмапа
    
    found_k = bsgs_solve(K, k_min, k_max, M)
    
    if found_k == secret_k:
        print(f"\n🎉 УСПЕХ! BSGS нашёл секретный ключ: {hex(found_k)}")
    else:
        print(f"\n❌ Не совпало: ожидали {hex(secret_k)}, получили {hex(found_k)}")


def demo_medium():
    """25-битный ключ — уже интереснее"""
    print("\n\n╔" + "═"*68 + "╗")
    print("║  ДЕМО BSGS: 25-битный ключ, хешмап 2^13 = 8192 записей" + " "*13 + "║")
    print("╚" + "═"*68 + "╝")
    
    # 25-битный ключ
    secret_k = 0x1ABCDEF
    
    print(f"\n🎯 Секретный ключ: k = {hex(secret_k)} = {secret_k}")
    print(f"   Битность: {secret_k.bit_length()} бит")
    
    K = scalar_mult(secret_k, G)
    
    k_min = 2**24
    k_max = 2**25
    M = 2**13
    
    found_k = bsgs_solve(K, k_min, k_max, M)
    
    if found_k == secret_k:
        print(f"\n🎉 УСПЕХ!")


def analyze_bsgs_for_puzzles():
    """Анализ применимости BSGS к разным puzzle"""
    print("\n\n╔" + "═"*68 + "╗")
    print("║  АНАЛИЗ: BSGS для разных Puzzle" + " "*36 + "║")
    print("╚" + "═"*68 + "╝")
    
    puzzles = [
        {'name': 'Puzzle 20', 'bits': 19, 'M': 2**10},
        {'name': 'Puzzle 30', 'bits': 29, 'M': 2**15},
        {'name': 'Puzzle 40', 'bits': 39, 'M': 2**20},   # оптимальный M ≈ √N
        {'name': 'Puzzle 40 (М=2^36 как предложил юзер)', 'bits': 39, 'M': 2**36},
        {'name': 'Puzzle 50', 'bits': 49, 'M': 2**25},
        {'name': 'Puzzle 66', 'bits': 65, 'M': 2**33},
        {'name': 'Puzzle 100', 'bits': 99, 'M': 2**50},
        {'name': 'Puzzle 135', 'bits': 134, 'M': 2**36},  # М=2^36 как у юзера
        {'name': 'Puzzle 135 (оптимальный M)', 'bits': 134, 'M': 2**67},
    ]
    
    print(f"\n{'Puzzle':<40} {'N':<12} {'M (baby)':<12} {'Giant':<15} {'Память':<15} {'Реально?'}")
    print("-"*115)
    
    for p in puzzles:
        N_range = 2**p['bits']
        M = p['M']
        giant = N_range // M
        
        # Память: каждая запись хешмапа ~32 байта (x-координата + скаляр)
        memory_bytes = M * 32
        
        if memory_bytes < 1024:
            mem_str = f"{memory_bytes} B"
        elif memory_bytes < 1024**2:
            mem_str = f"{memory_bytes/1024:.0f} KB"
        elif memory_bytes < 1024**3:
            mem_str = f"{memory_bytes/1024**2:.0f} MB"
        elif memory_bytes < 1024**4:
            mem_str = f"{memory_bytes/1024**3:.0f} GB"
        elif memory_bytes < 1024**5:
            mem_str = f"{memory_bytes/1024**4:.0f} TB"
        else:
            mem_str = f"{memory_bytes/1024**5:.0f} PB"
        
        # Реалистично ли?
        realistic = "✅" if memory_bytes < 100 * 1024**3 and giant < 10**12 else "❌"
        
        # Форматируем giant
        if giant < 10**6:
            giant_str = f"{giant:,}"
        else:
            giant_str = f"2^{giant.bit_length()-1}"
        
        N_str = f"2^{p['bits']}"
        M_str = f"2^{M.bit_length()-1}"
        
        print(f"{p['name']:<40} {N_str:<12} {M_str:<12} {giant_str:<15} {mem_str:<15} {realistic}")


def show_bsgs_math():
    """Математика BSGS и почему это работает"""
    print("\n\n╔" + "═"*68 + "╗")
    print("║  МАТЕМАТИКА BSGS" + " "*51 + "║")
    print("╚" + "═"*68 + "╝")
    print("""
🎓 BSGS (Baby-step Giant-step, Shanks 1971):

Задача: найти k такое, что K = k·G, k ∈ [0, N).

Разбиение:
    k = a · M + j
    где j ∈ [0, M) — "baby step"
        a ∈ [0, N/M) — "giant step"

Тогда:
    K = (a·M + j)·G
    K = a·M·G + j·G
    K - a·M·G = j·G
    ↑
    Ищем такое a, чтобы K - a·M·G лежало в предвычисленной таблице j·G

Алгоритм:
    1. Baby steps: для j = 0, 1, ..., M-1 вычисляем j·G, сохраняем в hashmap
    2. Giant steps: для a = 0, 1, ..., N/M-1 вычисляем K - a·M·G
                    проверяем, есть ли эта точка в hashmap
                    если да → k = a·M + j найден!

Сложность:
    Время:  M + N/M операций (оптимум при M = √N, тогда 2√N)
    Память: M записей (~32-64 байта каждая)

⚡ ЭТО РОВНО ТО, ЧТО ПРЕДЛОЖИЛ ПОЛЬЗОВАТЕЛЬ! ⚡

═══════════════════════════════════════════════════════════════════

📊 BSGS vs Kangaroo:

    BSGS:      2√N времени, √N памяти — детерминированный
    Kangaroo:  √N времени, мало памяти — вероятностный
    
    Kangaroo обычно быстрее (константы лучше), но BSGS ГАРАНТИРУЕТ найти.

═══════════════════════════════════════════════════════════════════

🎯 Твоя идея с M = 2^36 — это BSGS с "тяжёлым baby step":
    
    Для Puzzle 40:  giant steps = 2^39/2^36 = 8 — очень мало!
                    Но precomputation 2^36 = долго (~ несколько часов на CPU)
                    Kangaroo быстрее.
    
    Для Puzzle 135: giant steps = 2^134/2^36 = 2^98 — НЕВОЗМОЖНО.
                    Нужна память 2^36 · 32 = 2 TB — почти реально
                    но 2^98 giant steps нереально.
    """)


def show_time_memory_tradeoff():
    """Компромисс время-память для BSGS"""
    print("\n\n╔" + "═"*68 + "╗")
    print("║  КОМПРОМИСС ВРЕМЯ-ПАМЯТЬ ДЛЯ BSGS" + " "*35 + "║")
    print("╚" + "═"*68 + "╝")
    print("""
Общая формула: Работа = M + N/M
              Память = M

Минимум работы: M = √N, работа = 2√N, память = √N

Что если увеличить M сверх √N?
    Пример: N = 2^40, √N = 2^20
    
    M = 2^15: работа = 2^15 + 2^25 = 2^25, память = 32 KB
    M = 2^20: работа = 2^21, память = 32 MB (оптимум)
    M = 2^25: работа = 2^25, память = 1 GB
    M = 2^30: работа = 2^30, память = 32 GB
    M = 2^35: работа = 2^35, память = 1 TB
    M = 2^36: работа = 2^36, память = 2 TB
    
Т.е. большой M → большая память, но НЕ БЫСТРЕЕ (в общей работе)!

═══════════════════════════════════════════════════════════════════

Почему кажется, что "мало giant steps" = быстро?
    
    Твоя интуиция:
        M = 2^36, N = 2^40 → giant steps = 2^4 = 16 (мало!)
        Значит очень быстро!
    
    Но precomputation baby steps СТОИТ 2^36 операций.
    
    Общее: 2^36 (baby) + 16 (giant) = 2^36 операций.
    Оптимальный BSGS: 2 · 2^20 = 2^21 операций.
    
    Разница: 2^36 / 2^21 = 2^15 = 32,000 раз медленнее (по операциям)!

═══════════════════════════════════════════════════════════════════

💡 Но! Есть ситуация, где это ПОЛЕЗНО:

    Если хешмап 2^36 УЖЕ ПОСТРОЕН и его можно ПЕРЕИСПОЛЬЗОВАТЬ 
    для МНОГИХ разных target K:
    
        Первый K: 2^36 + 2^4 = 2^36 операций
        Каждый следующий K: только 2^4 = 16 операций!
    
    Если нужно решить 1000 puzzle 40, то:
        Один раз построить hashmap = 2^36
        1000 раз найти = 1000 · 2^4 = 2^14
        Итого: ~2^36 (почти константа за счёт reuse!)
    
    Против 1000 отдельных Kangaroo: 1000 · 2^19.5 = 2^29.5
    
    ⇒ Для МНОЖЕСТВА целей BSGS с большим M выгоден!
    """)


if __name__ == "__main__":
    # Демонстрация на маленьких примерах
    demo_small()
    demo_medium()
    
    # Анализ применимости
    analyze_bsgs_for_puzzles()
    
    # Математика
    show_bsgs_math()
    show_time_memory_tradeoff()
