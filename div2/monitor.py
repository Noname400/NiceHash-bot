#!/usr/bin/env python3
"""
Скрипт мониторинга прогресса воркеров
"""

import os
import time
from datetime import datetime

NUM_WORKERS = 5


def read_progress(worker_id):
    """Читает прогресс воркера"""
    filename = f'progress_worker_{worker_id}.txt'
    
    if not os.path.exists(filename):
        return {'checkpoints': 0, 'last_update': 'N/A'}
    
    with open(filename, 'r') as f:
        lines = f.readlines()
    
    if not lines:
        return {'checkpoints': 0, 'last_update': 'N/A'}
    
    last_line = lines[-1].strip()
    
    return {
        'checkpoints': len(lines),
        'last_update': last_line.split(' - ')[0] if ' - ' in last_line else 'N/A'
    }


def check_results():
    """Проверяет найденные результаты"""
    results = []
    
    for worker_id in range(1, NUM_WORKERS + 1):
        result_file = f'result_worker_{worker_id}.txt'
        if os.path.exists(result_file):
            with open(result_file, 'r') as f:
                content = f.read().strip()
            results.append({'worker_id': worker_id, 'result': content})
    
    return results


def main():
    """Основной цикл мониторинга"""
    print("=== Монитор прогресса воркеров ===\n")
    
    while True:
        os.system('clear' if os.name != 'nt' else 'cls')
        
        print(f"Время: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 70)
        
        # Проверка результатов
        results = check_results()
        if results:
            print("\n🎉 НАЙДЕНЫ РЕЗУЛЬТАТЫ!")
            for res in results:
                print(f"  Worker {res['worker_id']}: {res['result']}")
            break
        
        # Статус воркеров
        print(f"\n{'Worker':<10} {'Чекпоинты':<15} {'Последнее обновление'}")
        print("-" * 70)
        
        total_checkpoints = 0
        active_workers = 0
        
        for worker_id in range(1, NUM_WORKERS + 1):
            progress = read_progress(worker_id)
            total_checkpoints += progress['checkpoints']
            
            if progress['checkpoints'] > 0:
                active_workers += 1
            
            status = "✓ Активен" if progress['checkpoints'] > 0 else "⏸ Ожидание"
            print(f"{worker_id:<10} {progress['checkpoints']:<15} {progress['last_update']}")
        
        print("-" * 70)
        print(f"Активных воркеров: {active_workers}/{NUM_WORKERS}")
        print(f"Всего чекпоинтов выполнено: {total_checkpoints}")
        
        time.sleep(5)  # Обновление каждые 5 секунд


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nМониторинг остановлен.")
