"""
Тесты для главного модуля.
"""

import pytest
import tempfile
import os
from unittest.mock import patch, MagicMock
from pathlib import Path

from main import parse_arguments, validate_files, main


class TestMain:
    """Тесты для главного модуля."""
    
    def test_parse_arguments_valid(self):
        """Тест парсинга корректных аргументов."""
        with patch('sys.argv', ['main.py', '--files', 'file1.csv', 'file2.csv', '--report', 'student-performance']):
            args = parse_arguments()
            
            assert args.files == ['file1.csv', 'file2.csv']
            assert args.report == 'student-performance'
    
    def test_parse_arguments_short_form(self):
        """Тест парсинга аргументов в короткой форме."""
        with patch('sys.argv', ['main.py', '-f', 'file1.csv', '-r', 'student-performance']):
            args = parse_arguments()
            
            assert args.files == ['file1.csv']
            assert args.report == 'student-performance'
    
    def test_validate_files_all_exist(self):
        """Тест проверки существующих файлов."""
        with tempfile.NamedTemporaryFile(delete=False) as f:
            temp_file = f.name
        
        try:
            # Не должно быть исключений
            validate_files([temp_file])
        finally:
            os.unlink(temp_file)
    
    def test_validate_files_missing(self):
        """Тест проверки отсутствующих файлов."""
        with patch('sys.exit') as mock_exit:
            validate_files(['nonexistent_file.csv'])
            mock_exit.assert_called_once_with(1)
    
    @patch('main.ReportGenerator')
    @patch('main.DataProcessor')
    def test_main_success(self, mock_processor_class, mock_generator_class):
        """Тест успешного выполнения main."""
        # Настройка моков
        mock_processor = MagicMock()
        mock_processor_class.return_value = mock_processor
        mock_processor.load_data.return_value = [{'student_name': 'Иванов', 'grade': 5.0}]
        
        mock_generator = MagicMock()
        mock_generator_class.return_value = mock_generator
        mock_report = MagicMock()
        mock_generator.generate_report.return_value = mock_report
        
        # Создаем временный файл
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
            f.write("student_name,subject,teacher_name,date,grade\n")
            f.write("Иванов Иван,Математика,Петров,2023-10-10,5\n")
            temp_file = f.name
        
        try:
            with patch('sys.argv', ['main.py', '--files', temp_file, '--report', 'student-performance']):
                main()
            
            # Проверяем, что методы были вызваны
            mock_processor.load_data.assert_called_once()
            mock_generator.generate_report.assert_called_once()
            mock_report.display.assert_called_once()
        finally:
            os.unlink(temp_file)
    
    @patch('main.ReportGenerator')
    @patch('main.DataProcessor')
    def test_main_error_handling(self, mock_processor_class, mock_generator_class):
        """Тест обработки ошибок в main."""
        # Настройка мока для генерации ошибки
        mock_processor = MagicMock()
        mock_processor_class.return_value = mock_processor
        mock_processor.load_data.side_effect = Exception("Test error")
        
        # Создаем временный файл
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
            f.write("student_name,subject,teacher_name,date,grade\n")
            f.write("Иванов Иван,Математика,Петров,2023-10-10,5\n")
            temp_file = f.name
        
        try:
            with patch('sys.argv', ['main.py', '--files', temp_file, '--report', 'student-performance']):
                with patch('sys.exit') as mock_exit:
                    main()
                    mock_exit.assert_called_once_with(1)
        finally:
            os.unlink(temp_file)
