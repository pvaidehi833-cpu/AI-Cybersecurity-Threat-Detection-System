from sklearn.ensemble import RandomForestClassifier

# 🔹 Create model
def get_model():
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    return model