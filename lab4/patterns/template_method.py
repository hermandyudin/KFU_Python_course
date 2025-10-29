from abc import ABC, abstractmethod
from typing import List, Dict, Any


class TotalCalculator(ABC):
    """Абстрактный класс для шаблонного метода расчета стоимости"""

    def calculate_total(self, items: List[Dict[str, Any]]) -> float:
        """
        Шаблонный метод для расчета общей стоимости
        """
        base_total = self._get_base_total(items)
        adjusted_total = self._apply_adjustments(base_total)
        return self._finalize_total(adjusted_total)

    def _get_base_total(self, items: List[Dict[str, Any]]) -> float:
        """Получение базовой стоимости товаров"""
        return sum(item['price'] * item['quantity'] for item in items)

    @abstractmethod
    def _apply_adjustments(self, base_total: float) -> float:
        """Применение скидок или дополнительных сборов"""
        pass

    def _finalize_total(self, total: float) -> float:
        """Финальная обработка стоимости"""
        return round(total, 2)


class OnlineOrderCalculator(TotalCalculator):
    """Калькулятор для онлайн-заказов"""

    def _apply_adjustments(self, base_total: float) -> float:
        # Комиссия 2% для онлайн-заказов
        return base_total * 1.02


class PhoneOrderCalculator(TotalCalculator):
    """Калькулятор для телефонных заказов"""

    def _apply_adjustments(self, base_total: float) -> float:
        # Скидка 5% для телефонных заказов
        return base_total * 0.95


class StoreOrderCalculator(TotalCalculator):
    """Калькулятор для заказов в магазине"""

    def _apply_adjustments(self, base_total: float) -> float:
        # Без изменений для заказов в магазине
        return base_total
