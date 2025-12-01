import pandas as pd
from sklearn.ensemble import IsolationForest
import numpy as np


class IDSModel:
    def __init__(self):
        self.model = IsolationForest(contamination=0.1, random_state=42)
        self.is_trained = False

    def train(self, df: pd.DataFrame):
        # df: numeric feature columns
        self.model.fit(df)
        self.is_trained = True

    def predict(self, features: list):
        if not self.is_trained:
            # If not trained, treat as normal traffic
            return 1
        result = self.model.predict([features])
        return int(result[0])  # -1 = anomaly, 1 = normal


ids_model = IDSModel()


if __name__ == "__main__":
    # Simple dummy training for testing
    data = pd.DataFrame({
        "length": np.random.randint(10, 200, 100),
        "digits": np.random.randint(0, 20, 100),
        "spaces": np.random.randint(0, 10, 100),
    })
    ids_model.train(data)
    print("Model trained on dummy data.")
