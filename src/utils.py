# src/utils.py

import joblib
import datetime

# 🔹 Model save karne ke liye
def save_model(model, path):
    joblib.dump(model, path)
    print(f"✅ Model saved at {path}")


# 🔹 Model load karne ke liye
def load_model(path):
    model = joblib.load(path)
    print(f"✅ Model loaded from {path}")
    return model


# 🔹 Alert (Attack detected)
def generate_alert(index):
    message = f"ALERT: Threat detected at row {index}"
    print(message)
    log_to_file(message)


# 🔹 Normal activity
def normal_log(index):
    message = f"Normal activity at row {index}"
    print(message)
    log_to_file(message)


# 🔹 File me logs save karna
def log_to_file(message):
    current_time = datetime.datetime.now()

    # 🔥 IMPORTANT: encoding fix (emoji error avoid)
    with open("outputs/logs.txt", "a", encoding="utf-8") as file:
        file.write(f"{current_time} - {message}\n")