#!/usr/bin/env python3
"""
Поисковый скрипт для Worker 1
Автоматически сгенерирован
"""

import time
from datetime import datetime

# Конфигурация задания
WORKER_ID = 1
START_RANGE = 36893488147419103232
END_RANGE = 44272185776902923878
START_HEX = "0x20000000000000000"
END_HEX = "0x26666666666666666"

# Чекпоинты
CHECKPOINTS = [{'checkpoint_id': 0, 'start': 36893488147419103232, 'end': 36967275123713941438, 'start_hex': '0x20000000000000000', 'end_hex': '0x2010624dd2f1a9fbe', 'completed': False}, {'checkpoint_id': 1, 'start': 36967275123713941438, 'end': 37041062100008779644, 'start_hex': '0x2010624dd2f1a9fbe', 'end_hex': '0x2020c49ba5e353f7c', 'completed': False}, {'checkpoint_id': 2, 'start': 37041062100008779644, 'end': 37114849076303617850, 'start_hex': '0x2020c49ba5e353f7c', 'end_hex': '0x203126e978d4fdf3a', 'completed': False}, {'checkpoint_id': 3, 'start': 37114849076303617850, 'end': 37188636052598456056, 'start_hex': '0x203126e978d4fdf3a', 'end_hex': '0x204189374bc6a7ef8', 'completed': False}, {'checkpoint_id': 4, 'start': 37188636052598456056, 'end': 37262423028893294262, 'start_hex': '0x204189374bc6a7ef8', 'end_hex': '0x2051eb851eb851eb6', 'completed': False}]  # Первые 5 для примера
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
