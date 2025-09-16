from src.data_preprocessing.preprocess import load_and_clean_data, encode_features
from src.features.feature_engineering import prepare_features_labels
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
import joblib
import os

def train_models():
    df = load_and_clean_data("data/sample_agroforestry_dataset.csv")
    df = encode_features(df)
    X, y1, y2, y3 = prepare_features_labels(df)

    clf = RandomForestClassifier()
    clf.fit(X, y1)
    reg1 = RandomForestRegressor()
    reg1.fit(X, y2)
    reg2 = RandomForestRegressor()
    reg2.fit(X, y3)

    os.makedirs("models", exist_ok=True)
    joblib.dump(clf, "models/compatibility_model.pkl")
    joblib.dump(reg1, "models/score_model.pkl")
    joblib.dump(reg2, "models/yield_model.pkl")

if __name__ == '__main__':
    train_models()
