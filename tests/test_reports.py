"""
Тесты для модулей отчетов.
"""

import pytest
from unittest.mock import patch
from io import StringIO

from src.reports.student_performance_report import StudentPerformanceReport
from src.reports.report_generator import ReportGenerator


class TestStudentPerformanceReport:
    """Тесты для отчета об успеваемости студентов."""
    
    def setup_method(self):
        """Настройка перед каждым тестом."""
        self.report = StudentPerformanceReport()
        self.sample_data = [
            {'student_name': 'Иванов Иван', 'subject': 'Математика', 'teacher_name': 'Петров', 'date': '2023-10-10', 'grade': 5.0},
            {'student_name': 'Петрова Анна', 'subject': 'Физика', 'teacher_name': 'Сидоров', 'date': '2023-10-11', 'grade': 4.0},
            {'student_name': 'Иванов Иван', 'subject': 'Физика', 'teacher_name': 'Сидоров', 'date': '2023-10-12', 'grade': 3.0},
            {'student_name': 'Петрова Анна', 'subject': 'Химия', 'teacher_name': 'Козлов', 'date': '2023-10-13', 'grade': 5.0},
        ]
    
    def test_generate_report(self):
        """Тест генерации отчета."""
        report = self.report.generate(self.sample_data)
        
        assert report is self.report
        assert len(self.report.report_data) == 2
        
        # Проверяем, что студенты отсортированы по убыванию средней оценки
        assert self.report.report_data[0][0] == 'Петрова Анна'  # Средняя оценка 4.5
        assert self.report.report_data[1][0] == 'Иванов Иван'   # Средняя оценка 4.0
        
        # Проверяем правильность вычисления средних оценок
        petrova_avg = (4.0 + 5.0) / 2  # 4.5
        ivanov_avg = (5.0 + 3.0) / 2   # 4.0
        
        assert abs(self.report.report_data[0][1] - petrova_avg) < 0.01
        assert abs(self.report.report_data[1][1] - ivanov_avg) < 0.01
    
    def test_display_empty_data(self):
        """Тест отображения пустого отчета."""
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            self.report.display()
            output = mock_stdout.getvalue()
            assert "Нет данных для отображения" in output
    
    def test_display_with_data(self):
        """Тест отображения отчета с данными."""
        self.report.generate(self.sample_data)
        
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            self.report.display()
            output = mock_stdout.getvalue()
            
            assert "ОТЧЕТ ОБ УСПЕВАЕМОСТИ СТУДЕНТОВ" in output
            assert "Петрова Анна" in output
            assert "Иванов Иван" in output
            assert "4.5" in output  # Средняя оценка Петровой
            assert "4" in output  # Средняя оценка Иванова
    
    def test_get_name(self):
        """Тест получения названия отчета."""
        assert self.report.get_name() == "student-performance"
    
    def test_single_student_multiple_grades(self):
        """Тест обработки одного студента с несколькими оценками."""
        single_student_data = [
            {'student_name': 'Сидоров Петр', 'subject': 'Математика', 'teacher_name': 'Петров', 'date': '2023-10-10', 'grade': 5.0},
            {'student_name': 'Сидоров Петр', 'subject': 'Физика', 'teacher_name': 'Сидоров', 'date': '2023-10-11', 'grade': 4.0},
            {'student_name': 'Сидоров Петр', 'subject': 'Химия', 'teacher_name': 'Козлов', 'date': '2023-10-12', 'grade': 3.0},
        ]
        
        self.report.generate(single_student_data)
        
        assert len(self.report.report_data) == 1
        assert self.report.report_data[0][0] == 'Сидоров Петр'
        assert abs(self.report.report_data[0][1] - 4.0) < 0.01  # (5+4+3)/3 = 4.0


class TestReportGenerator:
    """Тесты для генератора отчетов."""
    
    def setup_method(self):
        """Настройка перед каждым тестом."""
        self.generator = ReportGenerator()
        self.sample_data = [
            {'student_name': 'Иванов Иван', 'subject': 'Математика', 'teacher_name': 'Петров', 'date': '2023-10-10', 'grade': 5.0},
        ]
    
    def test_generate_known_report(self):
        """Тест генерации известного отчета."""
        report = self.generator.generate_report('student-performance', self.sample_data)
        
        assert isinstance(report, StudentPerformanceReport)
        assert report.get_name() == 'student-performance'
    
    def test_generate_unknown_report(self):
        """Тест генерации неизвестного отчета."""
        with pytest.raises(ValueError, match="Неизвестный тип отчета"):
            self.generator.generate_report('unknown-report', self.sample_data)
    
    def test_get_available_reports(self):
        """Тест получения списка доступных отчетов."""
        reports = self.generator.get_available_reports()
        
        assert 'student-performance' in reports
        assert len(reports) >= 1
    
    def test_register_custom_report(self):
        """Тест регистрации пользовательского отчета."""
        class CustomReport(StudentPerformanceReport):
            def get_name(self):
                return "custom-report"
        
        self.generator.register_report('custom-report', CustomReport)
        
        assert 'custom-report' in self.generator.get_available_reports()
        
        report = self.generator.generate_report('custom-report', self.sample_data)
        assert isinstance(report, CustomReport)
        assert report.get_name() == 'custom-report'
