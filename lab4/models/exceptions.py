class InvalidOrderError(Exception):
    """Исключение для некорректных данных заказа"""
    pass


class PermissionDeniedError(Exception):
    """Исключение для отсутствия прав доступа"""
    pass


class OrderNotFoundError(Exception):
    """Исключение для ненайденного заказа"""
    pass
