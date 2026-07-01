#!/usr/bin/env python3
"""
Поисковый скрипт для Worker 2
Автоматически сгенерирован
"""

import time
from datetime import datetime

# Конфигурация задания
WORKER_ID = 2
START_RANGE = 44272185776902923878
END_RANGE = 51650883406386744524
START_HEX = "0x26666666666666666"
END_HEX = "0x2cccccccccccccccc"

# Чекпоинты
CHECKPOINTS = [{'checkpoint_id': 0, 'start': 44272185776902923878, 'end': 44345972753197762084, 'start_hex': '0x26666666666666666', 'end_hex': '0x2676c8b4395810624', 'completed': False}, {'checkpoint_id': 1, 'start': 44345972753197762084, 'end': 44419759729492600290, 'start_hex': '0x2676c8b4395810624', 'end_hex': '0x26872b020c49ba5e2', 'completed': False}, {'checkpoint_id': 2, 'start': 44419759729492600290, 'end': 44493546705787438496, 'start_hex': '0x26872b020c49ba5e2', 'end_hex': '0x26978d4fdf3b645a0', 'completed': False}, {'checkpoint_id': 3, 'start': 44493546705787438496, 'end': 44567333682082276702, 'start_hex': '0x26978d4fdf3b645a0', 'end_hex': '0x26a7ef9db22d0e55e', 'completed': False}, {'checkpoint_id': 4, 'start': 44567333682082276702, 'end': 44641120658377114908, 'start_hex': '0x26a7ef9db22d0e55e', 'end_hex': '0x26b851eb851eb851c', 'completed': False}]  # Первые 5 для примера
TOTAL_CHECKPOINTS = 101


def search_in_checkpoint(checkpoint):
    """
    Функция поиска в чекпоинте
    Здесь должна быть ваша логика поиска
    """
    start = checkpoint['start']
    end = checkpoint['end']
    
    print(f"  Поиск в диапазоне {hex(start)} - {hex(end)}")
    
    # Ваш алгоритм поиска здесь
    # Например:
    # for key in range(start, end):
    #     if check_key(key):
    #         return key
    
    # Симуляция работы
    time.sleep(0.1)
    
    return None


def save_progress(checkpoint_id):
    """Сохранение прогресса"""
    with open(f'progress_worker_{WORKER_ID}.txt', 'a') as f:
        f.write(f"{datetime.now()} - Checkpoint {checkpoint_id} completed\n")


def main():
    """Основная функция поиска"""
    print(f"=== Worker {WORKER_ID} запущен ===")
    print(f"Диапазон: {START_HEX} - {END_HEX}")
    print(f"Всего чекпоинтов: {TOTAL_CHECKPOINTS}\n")
    
    start_time = time.time()
    completed = 0
    
    # Загрузка всех чекпоинтов (в реальности загружайте из JSON)
    # checkpoints = load_checkpoints()
    
    for checkpoint in CHECKPOINTS:
        if checkpoint['completed']:
            continue
        
        print(f"Чекпоинт {checkpoint['checkpoint_id']}/{TOTAL_CHECKPOINTS}")
        
        result = search_in_checkpoint(checkpoint)
        
        if result:
            print(f"\n🎉 НАЙДЕНО! Ключ: {hex(result)}")
            with open(f'result_worker_{WORKER_ID}.txt', 'w') as f:
                f.write(f"Found key: {hex(result)}\n")
            return
        
        save_progress(checkpoint['checkpoint_id'])
        completed += 1
        
        # Прогресс
        progress = (completed / TOTAL_CHECKPOINTS) * 100
        elapsed = time.time() - start_time
        keys_per_sec = ((checkpoint['end'] - START_RANGE) / elapsed) if elapsed > 0 else 0
        
        print(f"  Прогресс: {progress:.2f}% | Скорость: {keys_per_sec:.2e} keys/s")
    
    print(f"\nРабота завершена. Ключ не найден в данном диапазоне.")
    print(f"Всего времени: {time.time() - start_time:.2f} сек")


if __name__ == "__main__":
    main()
