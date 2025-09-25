"""
Генератор отчетов.
"""

from typing import List, Dict, Any, Type
from .base_report import BaseReport
from .student_performance_report import StudentPerformanceReport


class ReportGenerator:
    """Класс для генерации различных типов отчетов."""
    
    def __init__(self):
        self._reports = {
            'student-performance': StudentPerformanceReport,
        }
    
    def register_report(self, name: str, report_class: Type[BaseReport]) -> None:
        """
        Регистрирует новый тип отчета.
        
        Args:
            name: Название отчета
            report_class: Класс отчета
        """
        self._reports[name] = report_class
    
    def generate_report(self, report_name: str, data: List[Dict[str, Any]]) -> BaseReport:
        """
        Генерирует отчет указанного типа.
        
        Args:
            report_name: Название отчета
            data: Данные для генерации отчета
            
        Returns:
            Сгенерированный отчет
            
        Raises:
            ValueError: Если тип отчета не поддерживается
        """
        if report_name not in self._reports:
            available_reports = ', '.join(self._reports.keys())
            raise ValueError(f"Неизвестный тип отчета: {report_name}. "
                           f"Доступные отчеты: {available_reports}")
        
        report_class = self._reports[report_name]
        report = report_class()
        return report.generate(data)
    
    def get_available_reports(self) -> List[str]:
        """
        Возвращает список доступных типов отчетов.
        
        Returns:
            Список названий отчетов
        """
        return list(self._reports.keys())
