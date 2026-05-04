from flask import Flask, request, jsonify, render_template

import pickle

import pandas as pd

 

app = Flask(__name__)

 

# Load model

model = pickle.load(open("model.pkl", "rb"))

 

# -----------------------------

# Preprocessing

# -----------------------------

def preprocess(data):

    total_bytes = data["bytes_sent"] + data["bytes_received"]

    login_ratio = data["failed_logins"] / (data["request_count"] + 1)

    is_suspicious_port = 1 if data["port"] in [4444, 5555] else 0

 

    return [[total_bytes, login_ratio, is_suspicious_port, data["request_count"]]]

 

# -----------------------------

# Dashboard

# -----------------------------

@app.route("/")

def home():

    df = pd.read_csv("logs.csv")

 

    logs = df.to_dict(orient="records")

 

    # 🔥 add prediction for each log

    for log in logs:

        features = preprocess(log)

        pred = model.predict(features)

 

        log["status"] = "anomaly" if pred[0] == -1 else "normal"

 

    return render_template("index.html", logs=logs)

 

# -----------------------------

# API endpoint

# -----------------------------

@app.route("/detect", methods=["POST"])

def detect():

    data = request.json

 

    features = preprocess(data)

    pred = model.predict(features)

 

    return jsonify({

        "result": "anomaly" if pred[0] == -1 else "normal"

    })

 

if __name__ == "__main__":

    app.run(debug=True)