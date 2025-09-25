"""
Отчет об успеваемости студентов.
"""

from collections import defaultdict
from typing import List, Dict, Any, Tuple
from tabulate import tabulate

from .base_report import BaseReport


class StudentPerformanceReport(BaseReport):
    """Отчет об успеваемости студентов с сортировкой по среднему баллу."""
    
    def __init__(self):
        self.data = []
        self.report_data = []
    
    def generate(self, data: List[Dict[str, Any]]) -> 'StudentPerformanceReport':
        """
        Генерирует отчет об успеваемости студентов.
        
        Args:
            data: Список словарей с данными об успеваемости
            
        Returns:
            Экземпляр отчета
        """
        self.data = data
        self.report_data = self._calculate_student_averages()
        return self
    
    def _calculate_student_averages(self) -> List[Tuple[str, float]]:
        """
        Вычисляет средние оценки студентов.
        
        Returns:
            Список кортежей (имя_студента, средняя_оценка)
        """
        student_grades = defaultdict(list)
        
        # Группируем оценки по студентам
        for record in self.data:
            student_name = record['student_name']
            grade = record['grade']
            student_grades[student_name].append(grade)
        
        # Вычисляем средние оценки
        averages = []
        for student_name, grades in student_grades.items():
            average_grade = sum(grades) / len(grades)
            averages.append((student_name, average_grade))
        
        # Сортируем по убыванию средней оценки
        averages.sort(key=lambda x: x[1], reverse=True)
        
        return averages
    
    def display(self) -> None:
        """Отображает отчет в виде таблицы."""
        if not self.report_data:
            print("Нет данных для отображения")
            return
        
        # Подготавливаем данные для таблицы
        table_data = []
        for i, (student_name, average_grade) in enumerate(self.report_data, 1):
            table_data.append([
                i,
                student_name,
                f"{average_grade:.2f}"
            ])
        
        # Заголовки таблицы
        headers = ["№", "Студент", "Средняя оценка"]
        
        # Выводим таблицу
        print("\n" + "="*50)
        print("ОТЧЕТ ОБ УСПЕВАЕМОСТИ СТУДЕНТОВ")
        print("="*50)
        print(tabulate(table_data, headers=headers, tablefmt="grid"))
        print("="*50)
    
    def get_name(self) -> str:
        """Возвращает название отчета."""
        return "student-performance"
