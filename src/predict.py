import pandas as pd
from src.utils import load_model, generate_alert, normal_log

def run_prediction():
    # 🔹 Load model
    model = load_model("models/model.pkl")

    # 🔹 Load sample data
    df = pd.read_csv("data/dataset.csv")

    X = df.drop("label", axis=1)

    # 🔹 Predict
    predictions = model.predict(X)

    print("\n🔍 Threat Detection Results:\n")

    for i, pred in enumerate(predictions):
        if pred == 1:
            generate_alert(i)
        else:
            normal_log(i)