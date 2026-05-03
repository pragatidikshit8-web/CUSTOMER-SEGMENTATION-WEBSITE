from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
from model import predict_cluster

app = Flask(__name__)
CORS(app)

# Load CSV once
df = pd.read_csv("Mall_Customers.csv")

@app.route("/data", methods=["GET"])
def get_data():
    data = df[['Annual Income (k$)', 'Spending Score (1-100)']].to_dict(orient="records")
    return jsonify(data)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    income = data["income"]
    score = data["score"]

    cluster = predict_cluster(income, score)

    return jsonify({"cluster": cluster})

if __name__ == "__main__":
    app.run(debug=True)