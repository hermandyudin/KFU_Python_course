from abc import ABC, abstractmethod


class Trackable(ABC):
    """Интерфейс для отслеживания статуса заказа"""

    @abstractmethod
    def track_status(self) -> str:
        pass


class Reportable(ABC):
    """Интерфейс для генерации счетов"""

    @abstractmethod
    def generate_invoice(self) -> str:
        pass
