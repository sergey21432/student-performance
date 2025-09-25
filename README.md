# Анализ успеваемости студентов

Скрипт для обработки CSV-файлов с данными об успеваемости студентов и формирования отчетов.

## Описание

Скрипт читает файлы с данными об успеваемости студентов и формирует отчеты. Поддерживается генерация отчета `student-performance`, который включает список студентов и их среднюю оценку, отсортированный по успеваемости.

## Установка

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd student-performance
```

2. Создайте виртуальное окружение:
```bash
python -m venv .venv
```

3. Активируйте виртуальное окружение:
```bash
# Windows
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate
```

4. Установите зависимости:
```bash
pip install -r requirements.txt
```

## Использование

### Основная команда

```bash
python main.py --files файл1.csv файл2.csv --report student-performance
```

### Параметры

- `--files` или `-f`: Пути к CSV файлам с данными об успеваемости (можно указать несколько файлов)
- `--report` или `-r`: Название отчета для генерации

### Примеры

```bash
# Обработка одного файла
python main.py --files data.csv --report student-performance

# Обработка нескольких файлов
python main.py --files data1.csv data2.csv data3.csv --report student-performance

# Использование коротких параметров
python main.py -f students.csv -r student-performance
```

## Формат данных

CSV файлы должны содержать следующие колонки:
- `student_name` - имя студента
- `subject` - предмет
- `teacher_name` - имя преподавателя
- `date` - дата (в формате YYYY-MM-DD)
- `grade` - оценка (число от 1 до 5)

### Пример CSV файла

```csv
student_name,subject,teacher_name,date,grade
Семенова Елена,Английский язык,Ковалева Анна,2023-10-10,5
Титов Владислав,География,Орлов Сергей,2023-10-12,4
Власова Алина,Биология,Ткаченко Наталья,2023-10-15,5
```

## Отчеты

### student-performance

Отчет об успеваемости студентов, включающий:
- Список студентов
- Среднюю оценку по всем предметам
- Сортировку по убыванию средней оценки

## Запуск тестов

```bash
pytest
```

Для более подробного вывода:
```bash
pytest -v
```

## Архитектура

Проект построен с учетом возможности легкого добавления новых типов отчетов:

- `src/data_processor.py` - обработка CSV файлов
- `src/reports/` - модули для генерации отчетов
  - `base_report.py` - базовый класс для отчетов
  - `student_performance_report.py` - отчет об успеваемости студентов
  - `report_generator.py` - генератор отчетов
- `main.py` - главный модуль с CLI интерфейсом
- `tests/` - тесты

## Добавление новых отчетов

Для добавления нового типа отчета:

1. Создайте класс, наследующий от `BaseReport`
2. Реализуйте методы `generate()`, `display()` и `get_name()`
3. Зарегистрируйте отчет в `ReportGenerator`

Пример:

```python
class TeacherPerformanceReport(BaseReport):
    def generate(self, data):
        # Логика генерации отчета
        return self
    
    def display(self):
        # Логика отображения отчета
        pass
    
    def get_name(self):
        return "teacher-performance"

# Регистрация
generator = ReportGenerator()
generator.register_report('teacher-performance', TeacherPerformanceReport)
```

## Разработка

### Работа с Git

1. **Клонирование репозитория:**
```bash
git clone <repository-url>
cd student-performance
```

2. **Создание новой ветки для разработки:**
```bash
git checkout -b feature/new-feature
```

3. **Добавление изменений:**
```bash
git add .
git commit -m "Описание изменений"
```

4. **Отправка изменений:**
```bash
git push origin feature/new-feature
```

### Структура проекта

```
student-performance/
├── main.py                    # Главный модуль с CLI
├── src/                       # Исходный код
│   ├── data_processor.py      # Обработка CSV данных
│   └── reports/               # Модули отчетов
│       ├── base_report.py     # Базовый класс отчетов
│       ├── student_performance_report.py  # Отчет об успеваемости
│       └── report_generator.py # Генератор отчетов
├── tests/                     # Тесты
├── test_data/                 # Тестовые данные
├── requirements.txt           # Зависимости
├── pytest.ini               # Конфигурация тестов
├── .gitignore               # Игнорируемые файлы
└── README.md                 # Документация
```

## Требования

- Python 3.7+
- tabulate (для красивого вывода таблиц)
- pytest (для тестов)
