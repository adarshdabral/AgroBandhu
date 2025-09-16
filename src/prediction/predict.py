import joblib
import pandas as pd

def load_models():
    clf = joblib.load("models/compatibility_model.pkl")
    reg1 = joblib.load("models/score_model.pkl")
    reg2 = joblib.load("models/yield_model.pkl")
    encoders = joblib.load("models/encoders.pkl")
    return clf, reg1, reg2, encoders

def predict(tree, crop, region, soil, climate):
    clf, reg1, reg2, encoders = load_models()
    input_data = pd.DataFrame([[tree, crop, region, soil, climate]],
                              columns=['Tree', 'Crop', 'Region', 'SoilType', 'Climate'])

    for col in input_data.columns:
        input_data[col] = encoders[col].transform(input_data[col])

    compatibility = clf.predict(input_data)[0]
    score = reg1.predict(input_data)[0]
    yield_outcome = reg2.predict(input_data)[0]

    return compatibility, score, yield_outcome
