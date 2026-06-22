import streamlit as st
import requests
import os

st.set_page_config(page_title="Telecom Churn Predictor", layout="centered")

st.title("📱 Прогнозирование оттока клиентов")
st.write("Заполните данные о клиенте, чтобы узнать вероятность его ухода.")

API_HOST = os.getenv("API_HOST", "127.0.0.1")
API_PORT = os.getenv("API_PORT", "8000")
API_URL = f"http://{API_HOST}:{API_PORT}/predict"

with st.form("customer_form"):
    st.subheader("Личные данные")
    col1, col2 = st.columns(2)
    with col1:
        gender = st.selectbox("Пол", ["Male", "Female"])
        senior_citizen = st.selectbox("Пожилой гражданин", [0, 1])
    with col2:
        partner = st.selectbox("Наличие партнёра", ["No", "Yes"])
        dependents = st.selectbox("Наличие иждивенцев", ["No", "Yes"])

    st.subheader("Параметры контракта")
    col3, col4, col5 = st.columns(3)
    with col3:
        tenure = st.number_input("Месяцев с компанией", min_value=0, value=12, step=1)
    with col4:
        contract = st.selectbox("Тип контракта", ["Month-to-month", "One year", "Two year"])
    with col5:
        paperless = st.selectbox("Электронный счёт", ["Yes", "No"])

    payment_method = st.selectbox(
        "Способ оплаты",
        ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"]
    )

    st.subheader("Финансы")
    col6, col7 = st.columns(2)
    with col6:
        monthly_charges = st.number_input("Ежемесячный платёж", min_value=0.0, value=50.0, step=1.0)
    with col7:
        total_charges = st.text_input("Общая сумма платежей", value="600.0")

    st.subheader("Подключённые услуги")
    col8, col9 = st.columns(2)
    with col8:
        phone_service = st.selectbox("Телефонная связь", ["Yes", "No"])
        multiple_lines = st.selectbox("Несколько линий", ["No", "Yes", "No phone service"])
        internet_service = st.selectbox("Интернет", ["DSL", "Fiber optic", "No"])
        online_security = st.selectbox("Блокировка сайтов", ["No", "Yes", "No internet service"])
    with col9:
        online_backup = st.selectbox("Облачное хранилище", ["No", "Yes", "No internet service"])
        device_protection = st.selectbox("Страховка оборудования", ["No", "Yes", "No internet service"])
        tech_support = st.selectbox("Техподдержка", ["No", "Yes", "No internet service"])
        streaming_tv = st.selectbox("Стриминговое ТВ", ["No", "Yes", "No internet service"])
        streaming_movies = st.selectbox("Стриминг фильмов", ["No", "Yes", "No internet service"])

    submit_button = st.form_submit_button(label="Рассчитать риск оттока")

if submit_button:
    payload = {
        "gender": gender,
        "SeniorCitizen": int(senior_citizen),
        "Partner": partner,
        "Dependents": dependents,
        "tenure": int(tenure),
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment_method,
        "MonthlyCharges": float(monthly_charges),
        "TotalCharges": str(total_charges)
    }

    try:
        response = requests.post(API_URL, json=payload)
        if response.status_code == 200:
            result = response.json()
            prob = result["churn_probability"]
            risk = result["risk_level"]

            st.success("🤖 Ответ модели успешно получен!")
            st.metric(label="Вероятность оттока", value=f"{prob * 100:.2f}%")

            if risk == "Low":
                st.info(f"Уровень риска: **{risk}** (Клиент лоялен)")
            elif risk == "Medium":
                st.warning(f"Уровень риска: **{risk}** (Рекомендуется предложить скидку)")
            else:
                st.error(f"Уровень риска: **{risk}** (Критический статус! Требуется удержание)")
        else:
            st.error(f"Ошибка бэкенда (Статус {response.status_code}): {response.text}")
    except Exception as e:
        st.error(f"Не удалось связаться с сервером FastAPI: {e}")