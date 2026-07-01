#!/usr/bin/env python3
"""
Примеры интеграции алгоритма деления с поисковыми системами
"""

from advanced_division import AdvancedDivision
from utils import DivisionAnalyzer
import time


class SearchIntegration:
    """Класс для интеграции с поисковыми алгоритмами"""
    
    def __init__(self, start_range, end_range):
        self.divider = AdvancedDivision(start_range, end_range)
        self.start_range = start_range
        self.end_range = end_range
    
    def create_distributed_tasks(self, num_workers, checkpoint_size=None):
        """
        Создает задания с чекпоинтами для распределенного поиска
        :param num_workers: Количество воркеров
        :param checkpoint_size: Размер чекпоинта (None = автоматически)
        :return: Список заданий с чекпоинтами
        """
        # Создаем основные задания
        tasks = self.divider.divide_balanced(num_workers)
        
        # Добавляем чекпоинты для каждого задания
        enhanced_tasks = []
        
        for task in tasks:
            task_size = task['size']
            
            # Автоматический размер чекпоинта (1% от задания)
            if checkpoint_size is None:
                checkpoint_size = max(task_size // 100, 1000000)
            
            # Создаем чекпоинты внутри задания
            checkpoints = []
            current = task['start']
            checkpoint_num = 0
            
            while current < task['end']:
                checkpoint_end = min(current + checkpoint_size, task['end'])
                checkpoints.append({
                    'checkpoint_id': checkpoint_num,
                    'start': current,
                    'end': checkpoint_end,
                    'start_hex': hex(current),
                    'end_hex': hex(checkpoint_end),
                    'completed': False
                })
                current = checkpoint_end
                checkpoint_num += 1
            
            enhanced_tasks.append({
                'worker_id': task['worker_id'],
                'main_range': {
                    'start': task['start'],
                    'end': task['end'],
                    'start_hex': task['start_hex'],
                    'end_hex': task['end_hex']
                },
                'checkpoints': checkpoints,
                'total_checkpoints': len(checkpoints),
                'progress': 0.0
            })
        
        return enhanced_tasks
    
    def generate_search_script(self, task, output_file):
        """
        Генерирует скрипт для поиска в диапазоне
        :param task: Задание для воркера
        :param output_file: Файл для сохранения скрипта
        """
        script = f'''#!/usr/bin/env python3
"""
Поисковый скрипт для Worker {task['worker_id']}
Автоматически сгенерирован
"""

import time
from datetime import datetime

# Конфигурация задания
WORKER_ID = {task['worker_id']}
START_RANGE = {task['main_range']['start']}
END_RANGE = {task['main_range']['end']}
START_HEX = "{task['main_range']['start_hex']}"
END_HEX = "{task['main_range']['end_hex']}"

# Чекпоинты
CHECKPOINTS = {task['checkpoints'][:5]}  # Первые 5 для примера
TOTAL_CHECKPOINTS = {task['total_checkpoints']}


def search_in_checkpoint(checkpoint):
    """
    Функция поиска в чекпоинте
    Здесь должна быть ваша логика поиска
    """
    start = checkpoint['start']
    end = checkpoint['end']
    
    print(f"  Поиск в диапазоне {{hex(start)}} - {{hex(end)}}")
    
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
    with open(f'progress_worker_{{WORKER_ID}}.txt', 'a') as f:
        f.write(f"{{datetime.now()}} - Checkpoint {{checkpoint_id}} completed\\n")


def main():
    """Основная функция поиска"""
    print(f"=== Worker {{WORKER_ID}} запущен ===")
    print(f"Диапазон: {{START_HEX}} - {{END_HEX}}")
    print(f"Всего чекпоинтов: {{TOTAL_CHECKPOINTS}}\\n")
    
    start_time = time.time()
    completed = 0
    
    # Загрузка всех чекпоинтов (в реальности загружайте из JSON)
    # checkpoints = load_checkpoints()
    
    for checkpoint in CHECKPOINTS:
        if checkpoint['completed']:
            continue
        
        print(f"Чекпоинт {{checkpoint['checkpoint_id']}}/{{TOTAL_CHECKPOINTS}}")
        
        result = search_in_checkpoint(checkpoint)
        
        if result:
            print(f"\\n🎉 НАЙДЕНО! Ключ: {{hex(result)}}")
            with open(f'result_worker_{{WORKER_ID}}.txt', 'w') as f:
                f.write(f"Found key: {{hex(result)}}\\n")
            return
        
        save_progress(checkpoint['checkpoint_id'])
        completed += 1
        
        # Прогресс
        progress = (completed / TOTAL_CHECKPOINTS) * 100
        elapsed = time.time() - start_time
        keys_per_sec = ((checkpoint['end'] - START_RANGE) / elapsed) if elapsed > 0 else 0
        
        print(f"  Прогресс: {{progress:.2f}}% | Скорость: {{keys_per_sec:.2e}} keys/s")
    
    print(f"\\nРабота завершена. Ключ не найден в данном диапазоне.")
    print(f"Всего времени: {{time.time() - start_time:.2f}} сек")


if __name__ == "__main__":
    main()
'''
        
        with open(output_file, 'w') as f:
            f.write(script)
        
        return f"Скрипт сохранен в {output_file}"
    
    def create_resume_config(self, tasks, output_file):
        """
        Создает конфигурацию для возобновления поиска
        :param tasks: Список заданий
        :param output_file: Файл конфигурации
        """
        config = {
            'version': '1.0',
            'created': time.strftime('%Y-%m-%d %H:%M:%S'),
            'range': {
                'start': self.start_range,
                'end': self.end_range,
                'start_hex': hex(self.start_range),
                'end_hex': hex(self.end_range)
            },
            'workers': tasks
        }
        
        import json
        with open(output_file, 'w') as f:
            json.dump(config, f, indent=2)
        
        return f"Конфигурация сохранена в {output_file}"
    
    def generate_monitor_script(self, num_workers, output_file='monitor.py'):
        """Генерирует скрипт мониторинга прогресса"""
        script = f'''#!/usr/bin/env python3
"""
Скрипт мониторинга прогресса воркеров
"""

import os
import time
from datetime import datetime

NUM_WORKERS = {num_workers}


def read_progress(worker_id):
    """Читает прогресс воркера"""
    filename = f'progress_worker_{{worker_id}}.txt'
    
    if not os.path.exists(filename):
        return {{'checkpoints': 0, 'last_update': 'N/A'}}
    
    with open(filename, 'r') as f:
        lines = f.readlines()
    
    if not lines:
        return {{'checkpoints': 0, 'last_update': 'N/A'}}
    
    last_line = lines[-1].strip()
    
    return {{
        'checkpoints': len(lines),
        'last_update': last_line.split(' - ')[0] if ' - ' in last_line else 'N/A'
    }}


def check_results():
    """Проверяет найденные результаты"""
    results = []
    
    for worker_id in range(1, NUM_WORKERS + 1):
        result_file = f'result_worker_{{worker_id}}.txt'
        if os.path.exists(result_file):
            with open(result_file, 'r') as f:
                content = f.read().strip()
            results.append({{'worker_id': worker_id, 'result': content}})
    
    return results


def main():
    """Основной цикл мониторинга"""
    print("=== Монитор прогресса воркеров ===\\n")
    
    while True:
        os.system('clear' if os.name != 'nt' else 'cls')
        
        print(f"Время: {{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}}")
        print("=" * 70)
        
        # Проверка результатов
        results = check_results()
        if results:
            print("\\n🎉 НАЙДЕНЫ РЕЗУЛЬТАТЫ!")
            for res in results:
                print(f"  Worker {{res['worker_id']}}: {{res['result']}}")
            break
        
        # Статус воркеров
        print(f"\\n{{'Worker':<10}} {{'Чекпоинты':<15}} {{'Последнее обновление'}}")
        print("-" * 70)
        
        total_checkpoints = 0
        active_workers = 0
        
        for worker_id in range(1, NUM_WORKERS + 1):
            progress = read_progress(worker_id)
            total_checkpoints += progress['checkpoints']
            
            if progress['checkpoints'] > 0:
                active_workers += 1
            
            status = "✓ Активен" if progress['checkpoints'] > 0 else "⏸ Ожидание"
            print(f"{{worker_id:<10}} {{progress['checkpoints']:<15}} {{progress['last_update']}}")
        
        print("-" * 70)
        print(f"Активных воркеров: {{active_workers}}/{{NUM_WORKERS}}")
        print(f"Всего чекпоинтов выполнено: {{total_checkpoints}}")
        
        time.sleep(5)  # Обновление каждые 5 секунд


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\\n\\nМониторинг остановлен.")
'''
        
        with open(output_file, 'w') as f:
            f.write(script)
        
        return f"Скрипт мониторинга сохранен в {output_file}"


def main():
    """Примеры использования интеграции"""
    print("=== Примеры интеграции с поисковыми системами ===\n")
    
    # Настройка
    start = 0x20000000000000000
    end = 0x40000000000000000
    
    integration = SearchIntegration(start, end)
    
    # 1. Создание заданий с чекпоинтами
    print("1. Создание распределенных заданий с чекпоинтами:")
    tasks = integration.create_distributed_tasks(num_workers=5)
    
    print(f"  Создано {len(tasks)} заданий")
    print(f"  Пример задания для Worker 1:")
    print(f"    Диапазон: {tasks[0]['main_range']['start_hex']} - {tasks[0]['main_range']['end_hex']}")
    print(f"    Чекпоинтов: {tasks[0]['total_checkpoints']}")
    
    # 2. Генерация поисковых скриптов
    print("\n2. Генерация поисковых скриптов:")
    for i, task in enumerate(tasks[:3], 1):
        script_file = f"worker_{task['worker_id']}_search.py"
        result = integration.generate_search_script(task, script_file)
        print(f"  {result}")
    
    # 3. Создание конфигурации для возобновления
    print("\n3. Создание конфигурации для возобновления:")
    config_file = "search_config.json"
    result = integration.create_resume_config(tasks, config_file)
    print(f"  {result}")
    
    # 4. Генерация скрипта мониторинга
    print("\n4. Генерация скрипта мониторинга:")
    result = integration.generate_monitor_script(num_workers=5)
    print(f"  {result}")
    
    # 5. Анализ задания
    print("\n5. Анализ распределения:")
    # Преобразуем для анализа
    analysis_parts = []
    for task in tasks:
        analysis_parts.append({
            'part_number': task['worker_id'],
            'start': task['main_range']['start'],
            'end': task['main_range']['end'],
            'start_hex': task['main_range']['start_hex'],
            'end_hex': task['main_range']['end_hex'],
            'size': task['main_range']['end'] - task['main_range']['start']
        })
    
    stats = DivisionAnalyzer.analyze_parts(analysis_parts)
    print(f"  Всего частей: {stats['total_parts']}")
    print(f"  Сбалансировано: {stats['is_balanced']}")
    print(f"  Средний размер: {stats['avg_size_hex']}")
    
    print("\n✓ Все файлы успешно созданы!")
    print("\nИнструкции по использованию:")
    print("  1. Запустите каждый worker_X_search.py на отдельной машине/GPU")
    print("  2. Запустите monitor.py для отслеживания прогресса")
    print("  3. Используйте search_config.json для возобновления при необходимости")


if __name__ == "__main__":
    main()
