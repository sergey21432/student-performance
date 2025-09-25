"""
Тесты для модуля data_processor.
"""

import pytest
import tempfile
import os
from pathlib import Path

from src.data_processor import DataProcessor


class TestDataProcessor:
    """Тесты для класса DataProcessor."""
    
    def setup_method(self):
        """Настройка перед каждым тестом."""
        self.processor = DataProcessor()
    
    def test_load_single_file_valid(self):
        """Тест загрузки корректного CSV файла."""
        # Создаем временный файл
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
            f.write("student_name,subject,teacher_name,date,grade\n")
            f.write("Иванов Иван,Математика,Петров Петр,2023-10-10,5\n")
            f.write("Петрова Анна,Физика,Сидоров Сидор,2023-10-11,4\n")
            temp_file = f.name
        
        try:
            data = self.processor._load_single_file(temp_file)
            
            assert len(data) == 2
            assert data[0]['student_name'] == 'Иванов Иван'
            assert data[0]['subject'] == 'Математика'
            assert data[0]['grade'] == 5.0
            assert data[1]['student_name'] == 'Петрова Анна'
            assert data[1]['grade'] == 4.0
        finally:
            os.unlink(temp_file)
    
    def test_load_single_file_missing_columns(self):
        """Тест загрузки файла с отсутствующими колонками."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
            f.write("student_name,subject,grade\n")  # Отсутствуют teacher_name и date
            f.write("Иванов Иван,Математика,5\n")
            temp_file = f.name
        
        try:
            with pytest.raises(ValueError, match="Отсутствуют обязательные колонки"):
                self.processor._load_single_file(temp_file)
        finally:
            os.unlink(temp_file)
    
    def test_load_single_file_invalid_grade(self):
        """Тест загрузки файла с некорректной оценкой."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
            f.write("student_name,subject,teacher_name,date,grade\n")
            f.write("Иванов Иван,Математика,Петров Петр,2023-10-10,6\n")  # Оценка больше 5
            temp_file = f.name
        
        try:
            with pytest.raises(ValueError, match="Некорректная оценка"):
                self.processor._load_single_file(temp_file)
        finally:
            os.unlink(temp_file)
    
    def test_load_single_file_empty_field(self):
        """Тест загрузки файла с пустыми полями."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
            f.write("student_name,subject,teacher_name,date,grade\n")
            f.write(",Математика,Петров Петр,2023-10-10,5\n")  # Пустое имя студента
            temp_file = f.name
        
        try:
            with pytest.raises(ValueError, match="Пустое значение в поле"):
                self.processor._load_single_file(temp_file)
        finally:
            os.unlink(temp_file)
    
    def test_load_single_file_nonexistent(self):
        """Тест загрузки несуществующего файла."""
        with pytest.raises(FileNotFoundError):
            self.processor._load_single_file("nonexistent_file.csv")
    
    def test_load_data_multiple_files(self):
        """Тест загрузки данных из нескольких файлов."""
        # Создаем два временных файла
        files = []
        try:
            for i in range(2):
                with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
                    f.write("student_name,subject,teacher_name,date,grade\n")
                    f.write(f"Студент{i},Предмет{i},Преподаватель{i},2023-10-1{i},5\n")
                    files.append(f.name)
            
            data = self.processor.load_data(files)
            
            assert len(data) == 2
            assert data[0]['student_name'] == 'Студент0'
            assert data[1]['student_name'] == 'Студент1'
        finally:
            for file in files:
                os.unlink(file)
    
    def test_process_row_valid(self):
        """Тест обработки корректной строки."""
        row = {
            'student_name': 'Иванов Иван',
            'subject': 'Математика',
            'teacher_name': 'Петров Петр',
            'date': '2023-10-10',
            'grade': '5'
        }
        
        processed = self.processor._process_row(row, 1)
        
        assert processed['student_name'] == 'Иванов Иван'
        assert processed['grade'] == 5.0
        assert processed['subject'] == 'Математика'
    
    def test_process_row_invalid_grade(self):
        """Тест обработки строки с некорректной оценкой."""
        row = {
            'student_name': 'Иванов Иван',
            'subject': 'Математика',
            'teacher_name': 'Петров Петр',
            'date': '2023-10-10',
            'grade': 'abc'
        }
        
        with pytest.raises(ValueError, match="Некорректная оценка"):
            self.processor._process_row(row, 1)
