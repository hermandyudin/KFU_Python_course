import json
import logging
from typing import List
from .models.orders import Order
from .models.exceptions import OrderNotFoundError


def setup_logging():
    """Настройка системы логирования"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('orders.log'),
            logging.StreamHandler()
        ]
    )


def check_permissions(required_role: str):
    """
    Декоратор для проверки прав доступа

    Args:
        required_role: Требуемая роль пользователя
    """

    def decorator(func):
        def wrapper(*args, **kwargs):
            user_role = kwargs.get('user_role', 'guest')
            if user_role != required_role:
                from .models.exceptions import PermissionDeniedError
                raise PermissionDeniedError(
                    f"Недостаточно прав. Требуется роль: {required_role}"
                )
            return func(*args, **kwargs)

        return wrapper

    return decorator


def save_orders_to_file(orders: List[Order], filename: str):
    """Сохраняет заказы в JSON файл"""
    data = [order.to_dict() for order in orders]
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_orders_from_file(filename: str) -> List[Order]:
    """Загружает заказы из JSON файла"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return [Order.from_dict(order_data) for order_data in data]
    except FileNotFoundError:
        raise OrderNotFoundError(f"Файл {filename} не найден")
