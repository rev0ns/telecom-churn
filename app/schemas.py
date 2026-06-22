from pydantic import BaseModel, Field
from typing import Literal

class CustomerIn(BaseModel):
    gender: Literal['Female', 'Male']
    SeniorCitizen: int = Field(..., ge=0, le=1)
    Partner: Literal['Yes', 'No']
    Dependents: Literal['Yes', 'No']
    tenure: int = Field(..., ge=0, description="Months the customer has stayed")
    PhoneService: Literal['Yes', 'No']
    MultipleLines: Literal['No phone service', 'No', 'Yes']
    InternetService: Literal['DSL', 'Fiber optic', 'No']
    OnlineSecurity: Literal['No', 'Yes', 'No internet service']
    OnlineBackup: Literal['No', 'Yes', 'No internet service']
    DeviceProtection: Literal['No', 'Yes', 'No internet service']
    TechSupport: Literal['No', 'Yes', 'No internet service']
    StreamingTV: Literal['No', 'Yes', 'No internet service']
    StreamingMovies: Literal['No', 'Yes', 'No internet service']
    Contract: Literal['Month-to-month', 'One year', 'Two year']
    PaperlessBilling: Literal['Yes', 'No']
    PaymentMethod: Literal['Electronic check', 'Mailed check', 'Bank transfer (automatic)', 'Credit card (automatic)']
    MonthlyCharges: float = Field(..., ge=0)
    TotalCharges: float = Field(..., ge=0)

class PredictOut(BaseModel):
    churn_probability: float = Field(..., description="Вероятность оттока от 0.0 до 1.0")
    prediction: int = Field(..., description="Класс: 1 — уйдет (Churn), 0 — останется")
    risk_level: Literal['Low', 'Medium', 'High'] = Field(..., description="Уровень риска для бизнеса")