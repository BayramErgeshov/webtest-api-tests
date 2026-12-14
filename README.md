# webtest-api-tests

Практика 13 по курсу «Тестирование web-приложений (автоматизация)».

API-тесты на Python (requests + pytest) для учебного API https://jsonplaceholder.typicode.com
и пайплайн GitHub Actions, который запускает их при каждом push и pull request.

Локальный запуск:

```
pip install -r requirements.txt
pytest tests/ -v
```

Базовый URL можно поменять через переменную окружения `API_BASE_URL`.
