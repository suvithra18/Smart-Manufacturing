import joblib

rf_model = joblib.load(
    "models/rf_model.pkl"
)

regression_model = joblib.load(
    "models/regression_model.pkl"
)

kmeans_model = joblib.load(
    "models/kmeans_model.pkl"
)

nb_model = joblib.load(
    "models/nb_model.pkl"
)

vectorizer = joblib.load(
    "models/vectorizer.pkl"
)