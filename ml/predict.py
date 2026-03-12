from flask import Flask,jsonify
import numpy as np
import joblib

app=Flask(__name__)

model=joblib.load("model.pkl")

@app.route("/predict")

def predict():

    features=np.array([[

        15,   # rain24
        40,   # rain72
        0.7,  # soil moisture
        28,   # slope
        0.5,  # ndvi
        600   # elevation

    ]])

    risk=model.predict_proba(features)[0][1]

    return jsonify({"landslide_risk":float(risk)})

app.run(host="0.0.0.0",port=5000)