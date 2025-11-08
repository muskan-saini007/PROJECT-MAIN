import pytest, tempfile, shutil, os
@pytest.fixture(autouse=True)
def tmp_env(monkeypatch):
    td = tempfile.mkdtemp()
    monkeypatch.setenv("MODEL_DIR", td)
    yield
    shutil.rmtree(td)
