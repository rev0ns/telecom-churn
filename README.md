# Прогнозирование оттока клиентов телеком-компании

ML-сервис для предсказания оттока клиентов (Customer Churn Prediction) на основе модели CatBoost, с FastAPI-бэкендом и Streamlit-интерфейсом.

## Архитектура

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│  Streamlit  │ ──> │   FastAPI    │ ──> │   CatBoost  │
│  (Frontend) │     │  (Backend)   │     │   (Model)   │
└─────────────┘     └──────────────┘     └─────────────┘
      :8501               :8000
```

## Быстрый запуск (Docker)

```bash
# Клонировать репозиторий
git clone https://github.com/rev0ns/telecom-churn.git
cd telecom-churn

# Запустить оба сервиса
docker compose up -d

# Проверить логи
docker compose logs -f
```

- **Streamlit UI**: http://localhost:8501
- **FastAPI API**: http://localhost:8000
- **Swagger документация**: http://localhost:8000/docs

## Локальный запуск (без Docker)

### 1. Установка зависимостей

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Запуск бэкенда

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 3. Запуск фронтенда (в отдельном терминале)

```bash
streamlit run app/client.py --server.port=8501
```

## API Endpoints

### `POST /predict`

Принимает данные клиента, возвращает вероятность оттока.

Пример запроса:

```json
{
  "gender": "Male",
  "SeniorCitizen": 0,
  "Partner": "No",
  "Dependents": "No",
  "tenure": 12,
  "PhoneService": "Yes",
  "MultipleLines": "No",
  "InternetService": "DSL",
  "OnlineSecurity": "No",
  "OnlineBackup": "Yes",
  "DeviceProtection": "No",
  "TechSupport": "No",
  "StreamingTV": "No",
  "StreamingMovies": "No",
  "Contract": "Month-to-month",
  "PaperlessBilling": "Yes",
  "PaymentMethod": "Electronic check",
  "MonthlyCharges": 50.0,
  "TotalCharges": 600.0
}
```

Пример ответа:

```json
{
  "churn_probability": 0.7421,
  "prediction": 1,
  "risk_level": "High"
}
```

### `GET /`

Проверка работоспособности сервиса.

## Метрики модели (CatBoost)

| Метрика | Значение |
|---------|----------|
| ROC-AUC | 0.8470 |
| PR-AUC | 0.6683 |
| Оптимальный порог | 0.383 |

## Структура проекта

```
telecom-churn/
├── app/
│   ├── __init__.py
│   ├── client.py          # Streamlit интерфейс
│   ├── main.py            # FastAPI сервер
│   ├── pipeline.py        # Предобработка данных и feature engineering
│   └── schemas.py         # Pydantic схемы
├── model/
│   └── catboost_model.cbm # Обученная модель CatBoost
├── notebooks/
│   └── model.ipynb        # Jupyter ноутбук с полным EDA и обучением
├── data/                  # Исходные данные (не загружаются в Git)
├── dockerfile
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## Технологии

- **Python 3.11**
- **CatBoost** — градиентный бустинг
- **FastAPI** — REST API
- **Streamlit** — пользовательский интерфейс
- **Docker / Docker Compose** — контейнеризация
- **Optuna** — оптимизация гиперпараметров
- **SHAP** — интерпретация модели
- **Jupyter Notebook** — анализ данных и прототипирование

## Ключевые выводы

- **Tenure** (длительность обслуживания) — самый важный признак: новые клиенты уходят чаще всего
- **Contract** (тип контракта) — Month-to-month даёт ~43% оттока против ~3% у двухлетних контрактов
- **Fiber optic** — самый рискованный тип интернета (42% оттока)
- **Electronic check** — способ оплаты с максимальным оттоком (45%)

## Лицензия

MIT
