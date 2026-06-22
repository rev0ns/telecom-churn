import pandas as pd
import numpy as np

CORRECT_FEATURES_ORDER = [
    'gender', 'SeniorCitizen', 'Partner', 'Dependents', 'tenure',
    'PhoneService', 'MultipleLines', 'InternetService', 'OnlineSecurity',
    'OnlineBackup', 'DeviceProtection', 'TechSupport', 'StreamingTV',
    'StreamingMovies', 'Contract', 'PaperlessBilling', 'PaymentMethod',
    'MonthlyCharges', 'TotalCharges', 'Contract_Months', 'Contract_Lifetime_Ratio',
    'Total_Services', 'IsAutomatedPayment', 'IsNewCustomer', 'HasFamily'
]

def prepare_features(raw_data: dict) -> pd.DataFrame:
    df = pd.DataFrame([raw_data])

    df['TotalCharges'] = df['TotalCharges'].replace(r'^\s*$', '0', regex=True).astype(float)

    contract_map = {'Month-to-month': 1, 'One year': 12, 'Two year': 24}
    df['Contract_Months'] = df['Contract'].map(contract_map)

    df['Contract_Lifetime_Ratio'] = np.where(df['tenure'] > 0, df['TotalCharges'] / df['MonthlyCharges'], 0)

    services = ['PhoneService', 'MultipleLines', 'OnlineSecurity', 'OnlineBackup',
                'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies']
    df['Total_Services'] = df[services].apply(lambda row: sum(row == 'Yes'), axis=1)

    df['IsAutomatedPayment'] = df['PaymentMethod'].str.contains('automatic', case=False).astype(int)

    df['IsNewCustomer'] = (df['tenure'] <= 6).astype(int)

    has_partner = df['Partner'] == 'Yes'
    has_deps = df['Dependents'] == 'Yes'
    df['HasFamily'] = (has_partner | has_deps).astype(int)

    df = df[CORRECT_FEATURES_ORDER]

    return df