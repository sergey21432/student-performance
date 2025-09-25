"""
Базовый класс для отчетов.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseReport(ABC):
    """Базовый класс для всех отчетов."""
    
    @abstractmethod
    def generate(self, data: List[Dict[str, Any]]) -> 'BaseReport':
        """
        Генерирует отчет на основе данных.
        
        Args:
            data: Список словарей с данными об успеваемости
            
        Returns:
            Экземпляр отчета
        """
        pass
    
    @abstractmethod
    def display(self) -> None:
        """Отображает отчет в консоли."""
        pass
    
    @abstractmethod
    def get_name(self) -> str:
        """Возвращает название отчета."""
        pass
