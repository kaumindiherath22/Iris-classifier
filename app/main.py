from fastapi import FastAPI
from pydantic import BaseModel
import joblib, numpy as np, os

app = FastAPI(title="Iris Classifier API", version="1.0.0")
model = joblib.load(os.getenv("MODEL_PATH", "/app/model.joblib"))
CLASSES = ["setosa", "versicolor", "virginica"]

class Flower(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

@app.get("/")
def root(): return {"status": "Iris Classifier is live", "docs": "/docs"}

@app.get("/health")
def health(): return {"status": "healthy"}

@app.post("/predict")
def predict(f: Flower):
    X = np.array([[f.sepal_length, f.sepal_width, f.petal_length, f.petal_width]])
    idx = int(model.predict(X)[0])
    probs = model.predict_proba(X)[0]
    return {
        "predicted_class": CLASSES[idx],
        "class_index": idx,
        "probabilities": {c: round(float(p), 4) for c, p in zip(CLASSES, probs)}
    }
