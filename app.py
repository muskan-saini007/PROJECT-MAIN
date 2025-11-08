from flask import Flask, request, jsonify
import numpy as np
import joblib
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

REQUESTS = Counter('api_requests_total', 'Total API requests', ['endpoint'])
app = Flask(__name__)

def load_model(path):
    return joblib.load(path)

model = None

@app.route('/health')
def health():
    return jsonify({"status":"ok"})

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

@app.route('/predict', methods=['POST'])
def predict():
    REQUESTS.labels(endpoint='/predict').inc()
    data = request.json
    country = request.args.get('country')
    X = np.array(data['inputs'])
    preds = model.predict(X)
    return jsonify({"country": country, "predictions": np.array(preds).tolist()})

@app.route('/predict_all', methods=['POST'])
def predict_all():
    REQUESTS.labels(endpoint='/predict_all').inc()
    X = np.array(request.json['inputs'])
    preds = model.predict(X)
    return jsonify({"predictions": np.array(preds).tolist()})

if __name__ == '__main__':
    model = load_model('../models/dummy_model.joblib')
    app.run(host='0.0.0.0', port=5000)
