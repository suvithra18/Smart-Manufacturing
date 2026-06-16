import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split

# Regression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# Classification
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier

# NLP
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Clustering
from sklearn.cluster import KMeans

# PCA
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# ==================================================
# STEP 1 : CREATE DATASET
# ==================================================

np.random.seed(42)

# Load Dataset
df = pd.read_csv(
    "data/Smart_Manufacturing_Analytics.csv"
)

print(df.head())

# ==================================================
# STEP 2 & 3 : REGRESSION
# ==================================================

print("\n===== RANDOM FOREST REGRESSION =====")

X_reg = df.drop("QualityScore", axis=1)
y_reg = df["QualityScore"]

X_train_reg, X_test_reg, y_train_reg, y_test_reg = train_test_split(
    X_reg,
    y_reg,
    test_size=0.2,
    random_state=42
)

reg_model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

reg_model.fit(X_train_reg, y_train_reg)

predictions = reg_model.predict(X_test_reg)

mae = mean_absolute_error(y_test_reg, predictions)
mse = mean_squared_error(y_test_reg, predictions)
rmse = np.sqrt(mse)
r2 = r2_score(y_test_reg, predictions)

print("MAE :", round(mae,2))
print("MSE :", round(mse,2))
print("RMSE:", round(rmse,2))
print("R2  :", round(r2,2))

joblib.dump(
    reg_model,
    "models/regression_model.pkl"
)

# ==================================================
# STEP 4 : CREATE DEFECTIVE COLUMN
# ==================================================

df["Defective"] = np.where(
    df["QualityScore"] < 75,
    1,
    0
)

X = df[
    [
        "Temperature",
        "Pressure",
        "MachineSpeed",
        "OperatorExperience",
        "ProductionTime"
    ]
]

y = df["Defective"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ==================================================
# STEP 5 : DECISION TREE
# ==================================================

print("\n===== DECISION TREE =====")

dt_model = DecisionTreeClassifier(
    random_state=42
)

dt_model.fit(X_train, y_train)

dt_acc = dt_model.score(X_test, y_test)

print("Accuracy:", round(dt_acc,2))

joblib.dump(
    dt_model,
    "models/dt_model.pkl"
)

# ==================================================
# STEP 6 : RANDOM FOREST
# ==================================================

print("\n===== RANDOM FOREST =====")

rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, y_train)

rf_acc = rf_model.score(X_test, y_test)

print("Accuracy:", round(rf_acc,2))

joblib.dump(
    rf_model,
    "models/rf_model.pkl"
)

# ==================================================
# STEP 7 : KNN
# ==================================================

print("\n===== KNN =====")

knn_model = KNeighborsClassifier(
    n_neighbors=5
)

knn_model.fit(X_train, y_train)

knn_acc = knn_model.score(X_test, y_test)

print("Accuracy:", round(knn_acc,2))

joblib.dump(
    knn_model,
    "models/knn_model.pkl"
)

# ==================================================
# STEP 8 : SVM
# ==================================================

print("\n===== SVM =====")

svm_model = SVC()

svm_model.fit(X_train, y_train)

svm_acc = svm_model.score(X_test, y_test)

print("Accuracy:", round(svm_acc,2))

joblib.dump(
    svm_model,
    "models/svm_model.pkl"
)

# ==================================================
# STEP 9 : NAIVE BAYES
# ==================================================

print("\n===== NAIVE BAYES =====")

feedback = [
    "Excellent machine performance",
    "Production quality is good",
    "Machine breakdown occurred",
    "Poor product quality",
    "Very efficient process"
]

labels = [
    "Positive",
    "Positive",
    "Negative",
    "Negative",
    "Positive"
]

vectorizer = CountVectorizer()

X_text = vectorizer.fit_transform(feedback)

nb_model = MultinomialNB()

nb_model.fit(X_text, labels)

sample = ["Machine quality is excellent"]

sample_vec = vectorizer.transform(sample)

print("Prediction:",
      nb_model.predict(sample_vec)[0])

joblib.dump(
    nb_model,
    "models/nb_model.pkl"
)

joblib.dump(
    vectorizer,
    "models/vectorizer.pkl"
)

# ==================================================
# STEP 10 : K-MEANS
# ==================================================

print("\n===== K-MEANS =====")

machine_data = df[
    [
        "Temperature",
        "Pressure",
        "MachineSpeed"
    ]
]

kmeans = KMeans(
    n_clusters=3,
    random_state=42
)

df["Cluster"] = kmeans.fit_predict(
    machine_data
)

print(df["Cluster"].value_counts())

joblib.dump(
    kmeans,
    "models/kmeans_model.pkl"
)

# ==================================================
# STEP 11 : PCA
# ==================================================

print("\n===== PCA =====")

features = df[
    [
        "Temperature",
        "Pressure",
        "MachineSpeed",
        "OperatorExperience",
        "ProductionTime"
    ]
]

scaled = StandardScaler().fit_transform(
    features
)

pca = PCA(
    n_components=2
)

pca_features = pca.fit_transform(
    scaled
)

print("PCA Shape:",
      pca_features.shape)

joblib.dump(
    pca,
    "models/pca_model.pkl"
)

# ==================================================
# STEP 12 : NEURAL NETWORK
# ==================================================

print("\n===== NEURAL NETWORK =====")

nn_model = MLPClassifier(
    hidden_layer_sizes=(64,32),
    max_iter=500,
    random_state=42
)

nn_model.fit(
    X_train,
    y_train
)

nn_acc = nn_model.score(
    X_test,
    y_test
)

print("Accuracy:",
      round(nn_acc,2))

joblib.dump(
    nn_model,
    "models/nn_model.pkl"
)

print("\nAll Models Saved Successfully!")


