"""
Модуль для обработки данных из CSV файлов.
"""

import csv
from pathlib import Path
from typing import List, Dict, Any


class DataProcessor:
    """Класс для обработки данных об успеваемости студентов."""
    
    def __init__(self):
        self.required_columns = ['student_name', 'subject', 'teacher_name', 'date', 'grade']
    
    def load_data(self, file_paths: List[str]) -> List[Dict[str, Any]]:
        """
        Загружает данные из CSV файлов.
        
        Args:
            file_paths: Список путей к CSV файлам
            
        Returns:
            Список словарей с данными об успеваемости
            
        Raises:
            ValueError: Если файл имеет неправильный формат
            FileNotFoundError: Если файл не найден
        """
        all_data = []
        
        for file_path in file_paths:
            data = self._load_single_file(file_path)
            all_data.extend(data)
        
        return all_data
    
    def _load_single_file(self, file_path: str) -> List[Dict[str, Any]]:
        """
        Загружает данные из одного CSV файла.
        
        Args:
            file_path: Путь к CSV файлу
            
        Returns:
            Список словарей с данными из файла
        """
        data = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                
                # Проверяем наличие всех необходимых колонок
                if not all(col in reader.fieldnames for col in self.required_columns):
                    missing_cols = [col for col in self.required_columns 
                                  if col not in reader.fieldnames]
                    raise ValueError(f"Отсутствуют обязательные колонки: {missing_cols}")
                
                for row_num, row in enumerate(reader, start=2):  # +2 для учета заголовка
                    try:
                        # Валидируем и преобразуем данные
                        processed_row = self._process_row(row, row_num)
                        data.append(processed_row)
                    except ValueError as e:
                        raise ValueError(f"Ошибка в строке {row_num} файла {file_path}: {e}")
        
        except FileNotFoundError:
            raise FileNotFoundError(f"Файл не найден: {file_path}")
        except Exception as e:
            raise ValueError(f"Ошибка при чтении файла {file_path}: {e}")
        
        return data
    
    def _process_row(self, row: Dict[str, str], row_num: int) -> Dict[str, Any]:
        """
        Обрабатывает одну строку данных.
        
        Args:
            row: Словарь с данными строки
            row_num: Номер строки для сообщений об ошибках
            
        Returns:
            Обработанный словарь с данными
        """
        processed = {}
        
        # Проверяем обязательные поля
        for field in self.required_columns:
            if not row[field] or not row[field].strip():
                raise ValueError(f"Пустое значение в поле '{field}'")
            processed[field] = row[field].strip()
        
        # Преобразуем оценку в число
        try:
            grade = float(processed['grade'])
            if not (1 <= grade <= 5):
                raise ValueError("Оценка должна быть от 1 до 5")
            processed['grade'] = grade
        except ValueError:
            raise ValueError(f"Некорректная оценка: {processed['grade']}")
        
        return processed
