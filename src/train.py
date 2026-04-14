from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from src.data_preprocessing import load_data, clean_data, split_data
from src.model import get_model
from src.utils import save_model

def train_model():
    # 🔹 Load
    df = load_data("data/dataset.csv")

    # 🔹 Clean
    df = clean_data(df)

    # 🔹 Split
    X, y = split_data(df)

    # 🔹 Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # 🔹 Model
    model = get_model()

    # 🔹 Train
    model.fit(X_train, y_train)

    # 🔹 Predict
    y_pred = model.predict(X_test)

    # 🔹 Report
    print("\n📊 Model Performance:")
    print(classification_report(y_test, y_pred))

    # 🔹 Save
    save_model(model, "models/model.pkl")