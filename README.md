## Стек

- Python (3.10+)
- pytest
- requests
- pydantic
- faker
- allure-pytest
- urllib3

---

## Запуск тестов

### 1. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 2. Запуск всех тестов
```bash
pytest
```

### 3. Запуск конкретной группы тестов
```bash
pytest -m smoke
pytest -m crud
pytest -m negative
pytest -m auth
```

### 4. Генерация и просмотр отчетов Allure
После выполнения тестов результаты сохраняются в папку `allure-results`.

Для просмотра локального отчёта Allure:
```bash
allure serve allure-results
```