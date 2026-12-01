# TravelPlanner API

REST API для планирования путешествий и расчёта бюджета поездок. Проект использует FastAPI, PostgreSQL, SQLAlchemy, Alembic и Docker Compose.

## Структура БД (5 таблиц)

1. `users` — пользователи.
2. `destinations` — города и страны назначения.
3. `trips` — поездки пользователя.
4. `trip_days` — дни конкретной поездки.
5. `activities` — активности в рамках дня.

Связи: `users 1:N trips`, `destinations 1:N trips`, `trips 1:N trip_days`, `trip_days 1:N activities`.

## API: 10 основных методов

| № | Метод | Endpoint | Описание |
|---|---|---|---|
| 1 | POST | `/destinations` | Создать направление |
| 2 | GET | `/destinations` | Список направлений |
| 3 | POST | `/users` | Создать пользователя |
| 4 | POST | `/trips` | Создать поездку |
| 5 | GET | `/trips` | Список поездок |
| 6 | GET | `/trips/{trip_id}` | Получить поездку |
| 7 | PUT | `/trips/{trip_id}` | Обновить поездку |
| 8 | DELETE | `/trips/{trip_id}` | Удалить поездку |
| 9 | POST | `/trip-days` | Добавить день поездки |
| 10 | POST | `/activities` | Добавить активность |

Дополнительный endpoint:

`GET /trips/{trip_id}/itinerary` — получение полной программы поездки с днями и активностями.

## API: 10 методов расчётов

Все методы используют идентификатор поездки `trip_id` и получают данные о поездке и её активностях.

Базовый адрес:

`/trips/{trip_id}/calculations`

| № | Метод | Endpoint | Описание |
|---|---|---|---|
| 1 | GET | `/duration` | Продолжительность поездки в днях |
| 2 | GET | `/daily-budget` | Дневной бюджет |
| 3 | GET | `/total-cost` | Общая стоимость активностей |
| 4 | GET | `/remaining-budget` | Остаток бюджета |
| 5 | GET | `/budget-usage` | Процент использования бюджета |
| 6 | GET | `/cost-per-day` | Средние расходы за день |
| 7 | GET | `/average-activity-cost` | Средняя стоимость активности |
| 8 | GET | `/daily-costs` | Расходы по каждому дню |
| 9 | GET | `/most-expensive-day` | Определение самого дорогого дня |
| 10 | GET | `/budget-status` | Проверка состояния бюджета |

### Примеры результатов расчётов

Продолжительность поездки:

```json
{
  "duration_days": 5
}
```

Общая стоимость активностей:

```json
{
  "total_cost": 350
}
```

Остаток бюджета:

```json
{
  "remaining_budget": 650
}
```

Состояние бюджета:

```json
{
  "budget_status": "within_budget"
}
```

Возможные статусы бюджета:

- `budget_not_set` — бюджет не установлен.
- `within_budget` — расходы находятся в пределах бюджета.
- `over_budget` — расходы превышают бюджет.

## Автоматическое тестирование

Проект содержит 20 автоматических тестов:

- 10 тестов функций расчётов.
- 10 тестов REST API-методов расчётов.

Запуск всех тестов:

```bash
cd api
python -m pytest -v
```

Запуск только тестов функций расчётов:

```bash
python -m pytest tests/test_calculations.py -v
```

Запуск только тестов API:

```bash
python -m pytest tests/test_api_calculations.py -v
```

API-тесты используют тестовые данные и не изменяют настоящую базу PostgreSQL.

## Пример сценария

Создайте направление:

```json
{
  "city": "Rome",
  "country": "Italy",
  "description": "Исторический город и музеи"
}
```

Создайте пользователя:

```json
{
  "full_name": "Alex Morgan",
  "email": "alex@example.com"
}
```

Создайте поездку, подставив реальные `user_id` и `destination_id` из ответов:

```json
{
  "title": "Летние каникулы в Риме",
  "start_date": "2026-07-10",
  "end_date": "2026-07-14",
  "budget": 1200,
  "user_id": 1,
  "destination_id": 1
}
```

После добавления дней и активностей можно использовать методы расчётов для анализа бюджета поездки.

https://github.com/zhuikovatanya/travelplanner
