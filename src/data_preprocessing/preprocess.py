import pandas as pd
from sklearn.preprocessing import LabelEncoder
import joblib
import os

def load_and_clean_data(filepath):
    df = pd.read_csv(filepath)
    df.dropna(inplace=True)
    return df

def encode_features(df):
    encoders = {}
    for col in ['Tree', 'Crop', 'Region', 'SoilType', 'Climate']:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le

    os.makedirs("models", exist_ok=True)
    joblib.dump(encoders, "models/encoders.pkl")
    return df
