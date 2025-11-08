import joblib
import numpy as np
from sklearn.dummy import DummyClassifier
from pathlib import Path
def test_model_output_shape(tmp_path):
    clf = DummyClassifier(strategy='most_frequent')
    X = np.zeros((5,4))
    y = np.array([0,1,0,1,0])
    clf.fit(X,y)
    p = tmp_path / "m.joblib"
    joblib.dump(clf, str(p))
    loaded = joblib.load(str(p))
    out = loaded.predict(np.zeros((3,4)))
    assert out.shape[0] == 3
