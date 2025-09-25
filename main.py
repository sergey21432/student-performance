#!/usr/bin/env python3
"""
Скрипт для анализа успеваемости студентов.
Читает CSV файлы с данными об успеваемости и формирует отчеты.
"""

import argparse
import sys
from pathlib import Path

from src.data_processor import DataProcessor
from src.reports.report_generator import ReportGenerator


def parse_arguments():
    """Парсинг аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Анализ успеваемости студентов",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Примеры использования:
  python main.py --files data1.csv data2.csv --report student-performance
  python main.py -f students.csv -r student-performance
        """
    )
    
    parser.add_argument(
        '--files', '-f',
        nargs='+',
        required=True,
        help='Пути к CSV файлам с данными об успеваемости'
    )
    
    parser.add_argument(
        '--report', '-r',
        required=True,
        help='Название отчета для генерации'
    )
    
    return parser.parse_args()


def validate_files(file_paths):
    """Проверка существования файлов."""
    missing_files = []
    for file_path in file_paths:
        if not Path(file_path).exists():
            missing_files.append(file_path)
    
    if missing_files:
        print(f"Ошибка: Файлы не найдены: {', '.join(missing_files)}")
        sys.exit(1)


def main():
    """Основная функция."""
    args = parse_arguments()
    
    # Проверяем существование файлов
    validate_files(args.files)
    
    try:
        # Обрабатываем данные
        processor = DataProcessor()
        data = processor.load_data(args.files)
        
        # Генерируем отчет
        report_generator = ReportGenerator()
        report = report_generator.generate_report(args.report, data)
        
        # Выводим отчет
        report.display()
        
    except Exception as e:
        print(f"Ошибка при обработке данных: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
