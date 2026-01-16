import pytest
from fastapi.testclient import TestClient
from mixcom_business.app import app


@pytest.fixture
def client():
    return TestClient(app)
