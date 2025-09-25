"""
Пакет для генерации отчетов.
"""

from .report_generator import ReportGenerator
from .student_performance_report import StudentPerformanceReport
from .base_report import BaseReport

__all__ = ['ReportGenerator', 'StudentPerformanceReport', 'BaseReport']
