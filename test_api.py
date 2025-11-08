import json
from api.app import app
import numpy as np
import joblib
import os

class Dummy:
    def predict(self, X):
        return np.zeros((len(X),1))

def test_health():
    client = app.test_client()
    res = client.get('/health')
    assert res.status_code == 200
    assert res.json['status'] == 'ok'

def test_predict_single_country(monkeypatch, tmp_path):
    client = app.test_client()
    sample = {"inputs": [[0.0]*10]}
    monkeypatch.setenv("MODEL_DIR", str(tmp_path))
    monkeypatch.setattr('api.app.model', Dummy())
    res = client.post('/predict?country=Testland', json=sample)
    assert res.status_code == 200
    assert 'predictions' in res.json

def test_predict_all(monkeypatch):
    client = app.test_client()
    sample = {"inputs": [[0.0]*10, [0.1]*10]}
    monkeypatch.setattr('api.app.model', Dummy())
    res = client.post('/predict_all', json=sample)
    assert res.status_code == 200
    assert len(res.json['predictions']) == 2
