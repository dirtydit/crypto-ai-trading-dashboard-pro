from sklearn.ensemble import RandomForestClassifier
import numpy as np

class SimpleMLModel:

    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=50)

    def train(self, df):

        df = df.dropna()

        X = df[["close","volume"]].values[:-1]

        y = (df["close"].shift(-1) > df["close"]).astype(int)[:-1]

        self.model.fit(X, y)

    def predict(self, df):

        X = df[["close","volume"]].values[-1:]

        pred = self.model.predict(X)[0]

        return pred