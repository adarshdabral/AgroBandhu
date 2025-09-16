def prepare_features_labels(df):
    feature_cols = ['Tree', 'Crop', 'Region', 'SoilType', 'Climate']
    X = df[feature_cols]
    y1 = df['Compatibility']
    y2 = df['CompatibilityScore']
    y3 = df['YieldOutcome']
    return X, y1, y2, y3
