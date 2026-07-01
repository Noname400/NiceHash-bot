#!/usr/bin/env python3
"""
Калькулятор ресурсов и вероятностей для алгоритма Кенгуру
Оценка необходимых ресурсов, времени и вероятности успеха
"""

import math
from puzzle_135_kangaroo import Puzzle135Kangaroo


class KangarooCalculator:
    """Калькулятор для оценки ресурсов алгоритма Кенгуру"""
    
    def __init__(self):
        self.puzzle = Puzzle135Kangaroo()
    
    def calculate_probability(self, ranges_searched, total_ranges=512):
        """
        Рассчитывает вероятность нахождения ключа
        :param ranges_searched: Количество проверенных диапазонов
        :param total_ranges: Общее количество диапазонов
        :return: Словарь с вероятностью
        """
        if ranges_searched >= total_ranges:
            ranges_searched = total_ranges
        
        probability = (ranges_searched / total_ranges) * 100
        
        return {
            'ranges_searched': ranges_searched,
            'total_ranges': total_ranges,
            'probability_percent': probability,
            'probability_fraction': f"{ranges_searched}/{total_ranges}",
            'remaining_ranges': total_ranges - ranges_searched,
            'coverage': f"{probability:.2f}%"
        }
    
    def calculate_gpu_requirements(self, target_time_days, range_size=2**125):
        """
        Рассчитывает необходимое количество GPU для достижения цели за заданное время
        :param target_time_days: Целевое время в днях
        :param range_size: Размер диапазона для поиска
        :return: Требования к GPU
        """
        # Параметры Кенгуру
        params = self.puzzle.calculate_kangaroo_params(range_size)
        operations_needed = params['expected_operations']
        
        # Конвертируем время в секунды
        target_seconds = target_time_days * 24 * 60 * 60
        
        # Необходимая скорость (операций в секунду)
        required_speed = operations_needed / target_seconds
        
        # Типичные скорости GPU
        gpu_types = {
            'RTX 3060': 200_000_000,      # 200 MKey/s
            'RTX 3070': 500_000_000,      # 500 MKey/s
            'RTX 3080': 1_000_000_000,    # 1 GKey/s
            'RTX 3090': 1_500_000_000,    # 1.5 GKey/s
            'RTX 4070': 800_000_000,      # 800 MKey/s
            'RTX 4080': 1_800_000_000,    # 1.8 GKey/s
            'RTX 4090': 2_500_000_000,    # 2.5 GKey/s
            'A100': 5_000_000_000,        # 5 GKey/s (data center)
        }
        
        requirements = {
            'target_days': target_time_days,
            'operations_needed': operations_needed,
            'required_speed_per_sec': required_speed,
            'gpu_requirements': {}
        }
        
        for gpu_name, speed in gpu_types.items():
            num_gpus = math.ceil(required_speed / speed)
            actual_time = operations_needed / (speed * num_gpus) / (24 * 60 * 60)
            
            requirements['gpu_requirements'][gpu_name] = {
                'speed_per_gpu': speed,
                'gpus_needed': num_gpus,
                'total_speed': speed * num_gpus,
                'actual_time_days': actual_time,
                'cost_estimate_usd': num_gpus * 500  # Примерная оценка
            }
        
        return requirements
    
    def calculate_electricity_cost(self, num_gpus, gpu_power_watts, days, cost_per_kwh=0.1):
        """
        Рассчитывает стоимость электроэнергии
        :param num_gpus: Количество GPU
        :param gpu_power_watts: Мощность одной GPU в ваттах
        :param days: Время работы в днях
        :param cost_per_kwh: Стоимость кВт·ч
        :return: Стоимость и потребление
        """
        hours = days * 24
        kwh_per_gpu = (gpu_power_watts / 1000) * hours
        total_kwh = kwh_per_gpu * num_gpus
        total_cost = total_kwh * cost_per_kwh
        
        return {
            'num_gpus': num_gpus,
            'gpu_power_watts': gpu_power_watts,
            'days': days,
            'hours': hours,
            'kwh_per_gpu': kwh_per_gpu,
            'total_kwh': total_kwh,
            'cost_per_kwh_usd': cost_per_kwh,
            'total_cost_usd': total_cost,
            'daily_cost_usd': total_cost / days if days > 0 else 0
        }
    
    def calculate_cloud_cost(self, gpu_type, num_gpus, days):
        """
        Рассчитывает стоимость аренды в облаке
        :param gpu_type: Тип GPU
        :param num_gpus: Количество GPU
        :param days: Время работы в днях
        :return: Стоимость аренды
        """
        # Примерные цены за час (USD)
        cloud_prices = {
            'RTX 3060': 0.30,
            'RTX 3070': 0.50,
            'RTX 3080': 0.70,
            'RTX 3090': 1.00,
            'RTX 4070': 0.60,
            'RTX 4080': 1.20,
            'RTX 4090': 1.50,
            'A100': 3.00,
        }
        
        if gpu_type not in cloud_prices:
            gpu_type = 'RTX 4090'  # default
        
        price_per_hour = cloud_prices[gpu_type]
        hours = days * 24
        total_cost = price_per_hour * hours * num_gpus
        
        return {
            'gpu_type': gpu_type,
            'num_gpus': num_gpus,
            'days': days,
            'hours': hours,
            'price_per_hour_usd': price_per_hour,
            'price_per_day_usd': price_per_hour * 24,
            'total_cost_usd': total_cost,
            'cost_per_gpu_usd': total_cost / num_gpus if num_gpus > 0 else 0
        }
    
    def estimate_roi(self, investment_usd, potential_reward_usd, success_probability):
        """
        Оценка возврата инвестиций (ROI)
        :param investment_usd: Инвестиции в USD
        :param potential_reward_usd: Потенциальная награда в USD
        :param success_probability: Вероятность успеха (0-1)
        :return: Анализ ROI
        """
        expected_value = potential_reward_usd * success_probability
        net_profit = expected_value - investment_usd
        roi_percent = (net_profit / investment_usd * 100) if investment_usd > 0 else 0
        
        return {
            'investment_usd': investment_usd,
            'potential_reward_usd': potential_reward_usd,
            'success_probability': success_probability,
            'success_probability_percent': success_probability * 100,
            'expected_value_usd': expected_value,
            'net_profit_usd': net_profit,
            'roi_percent': roi_percent,
            'breakeven_probability': investment_usd / potential_reward_usd if potential_reward_usd > 0 else 0,
            'is_profitable': net_profit > 0
        }
    
    def compare_scenarios(self):
        """
        Сравнивает различные сценарии поиска
        """
        scenarios = [
            {'name': '1 GPU × 1 год', 'gpus': 1, 'days': 365, 'gpu_type': 'RTX 4090'},
            {'name': '10 GPU × 30 дней', 'gpus': 10, 'days': 30, 'gpu_type': 'RTX 4090'},
            {'name': '50 GPU × 7 дней', 'gpus': 50, 'days': 7, 'gpu_type': 'RTX 4090'},
            {'name': '100 GPU × 3 дня', 'gpus': 100, 'days': 3, 'gpu_type': 'RTX 4090'},
        ]
        
        comparison = {
            'scenarios': []
        }
        
        for scenario in scenarios:
            # Стоимость облака
            cloud = self.calculate_cloud_cost(
                scenario['gpu_type'], 
                scenario['gpus'], 
                scenario['days']
            )
            
            # Электричество (если свои GPU)
            electricity = self.calculate_electricity_cost(
                scenario['gpus'],
                450,  # RTX 4090 ~ 450W
                scenario['days'],
                0.10
            )
            
            comparison['scenarios'].append({
                'name': scenario['name'],
                'gpus': scenario['gpus'],
                'days': scenario['days'],
                'cloud_cost_usd': cloud['total_cost_usd'],
                'electricity_cost_usd': electricity['total_cost_usd'],
                'own_hardware_saving': cloud['total_cost_usd'] - electricity['total_cost_usd']
            })
        
        return comparison


def main():
    """Демонстрация калькулятора"""
    print("="*80)
    print("КАЛЬКУЛЯТОР РЕСУРСОВ ДЛЯ АЛГОРИТМА КЕНГУРУ")
    print("="*80)
    print()
    
    calc = KangarooCalculator()
    
    # Вероятность нахождения
    print("📊 ВЕРОЯТНОСТЬ НАХОЖДЕНИЯ КЛЮЧА:")
    print("-"*80)
    
    search_scenarios = [10, 50, 100, 256, 512]
    for searched in search_scenarios:
        prob = calc.calculate_probability(searched, 512)
        coverage_str = f"{prob['probability_percent']:.2f}%"
        print(f"Проверено {searched:3d} диапазонов: {coverage_str:>7} "
              f"(осталось {prob['remaining_ranges']:3d})")
    
    # Требования к GPU
    print("\n" + "="*80)
    print("🖥️  ТРЕБОВАНИЯ К GPU (для поиска в одном 125-бит диапазоне):")
    print("-"*80)
    
    target_days = [30, 90, 180, 365]
    print(f"\nДля разных целевых сроков:\n")
    
    for days in target_days:
        reqs = calc.calculate_gpu_requirements(days)
        print(f"Цель: {days} дней")
        print(f"  Необходимая скорость: {reqs['required_speed_per_sec']:,.0f} ops/s")
        print(f"  RTX 4090: {reqs['gpu_requirements']['RTX 4090']['gpus_needed']} GPU")
        print(f"  RTX 3080: {reqs['gpu_requirements']['RTX 3080']['gpus_needed']} GPU")
        print()
    
    # Стоимость электроэнергии
    print("="*80)
    print("⚡ СТОИМОСТЬ ЭЛЕКТРОЭНЕРГИИ:")
    print("-"*80)
    
    elec_scenarios = [
        (10, 30, "10 GPU × 30 дней"),
        (50, 7, "50 GPU × 7 дней"),
        (100, 3, "100 GPU × 3 дня"),
    ]
    
    for gpus, days, name in elec_scenarios:
        elec = calc.calculate_electricity_cost(gpus, 450, days, 0.10)
        print(f"{name}:")
        print(f"  Потребление: {elec['total_kwh']:,.1f} кВт·ч")
        print(f"  Стоимость: ${elec['total_cost_usd']:,.2f} (${elec['daily_cost_usd']:.2f}/день)")
        print()
    
    # Стоимость облака
    print("="*80)
    print("☁️  СТОИМОСТЬ АРЕНДЫ В ОБЛАКЕ:")
    print("-"*80)
    
    for gpus, days, name in elec_scenarios:
        cloud = calc.calculate_cloud_cost('RTX 4090', gpus, days)
        print(f"{name}:")
        print(f"  Стоимость аренды: ${cloud['total_cost_usd']:,.2f}")
        print(f"  В день: ${cloud['price_per_day_usd'] * gpus:,.2f}")
        print()
    
    # Сравнение сценариев
    print("="*80)
    print("📈 СРАВНЕНИЕ СЦЕНАРИЕВ:")
    print("-"*80)
    
    comparison = calc.compare_scenarios()
    print(f"{'Сценарий':<20} {'Облако':>12} {'Электр.':>12} {'Экономия':>12}")
    print("-"*80)
    
    for s in comparison['scenarios']:
        print(f"{s['name']:<20} ${s['cloud_cost_usd']:>10,.0f} "
              f"${s['electricity_cost_usd']:>10,.0f} "
              f"${s['own_hardware_saving']:>10,.0f}")
    
    # ROI анализ
    print("\n" + "="*80)
    print("💰 АНАЛИЗ ВОЗВРАТА ИНВЕСТИЦИЙ (ROI):")
    print("-"*80)
    print("\nПример: Поиск в Puzzle 135 (гипотетическая награда $10,000)")
    print()
    
    # Разные сценарии инвестиций
    roi_scenarios = [
        (1000, 10000, 0.05, "Консервативный (5% покрытие)"),
        (5000, 10000, 0.20, "Умеренный (20% покрытие)"),
        (10000, 10000, 0.50, "Агрессивный (50% покрытие)"),
    ]
    
    for invest, reward, prob, name in roi_scenarios:
        roi = calc.estimate_roi(invest, reward, prob)
        status = "✓ Выгодно" if roi['is_profitable'] else "✗ Убыточно"
        print(f"{name}:")
        print(f"  Инвестиции: ${roi['investment_usd']:,.0f}")
        print(f"  Вероятность успеха: {roi['success_probability_percent']:.1f}%")
        print(f"  Ожидаемая прибыль: ${roi['net_profit_usd']:,.0f}")
        print(f"  ROI: {roi['roi_percent']:.1f}%")
        print(f"  Статус: {status}")
        print()
    
    # Рекомендации
    print("="*80)
    print("💡 РЕКОМЕНДАЦИИ:")
    print("-"*80)
    print()
    print("1. Оптимальный вариант для начала:")
    print("   • 10-20 GPU × 30 дней")
    print("   • Покрытие: ~20-40 диапазонов")
    print("   • Стоимость: $10,000-20,000 (облако)")
    print()
    print("2. Для снижения затрат:")
    print("   • Используйте собственное оборудование")
    print("   • Экономия на электричестве: 90-95%")
    print()
    print("3. Стратегия поиска:")
    print("   • Начните с приоритетных диапазонов")
    print("   • Используйте стратегию 'От середины'")
    print("   • Мониторьте прогресс каждые 24 часа")
    print()
    
    print("="*80)
    print("✅ КАЛЬКУЛЯЦИЯ ЗАВЕРШЕНА")
    print("="*80)
    print()


if __name__ == "__main__":
    main()
