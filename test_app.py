import pytest
from fastapi.testclient import TestClient

from app import app

client = TestClient(app)

VALID = {"sensor_id": "P-104", "temperature_c": 51.2, "vibration_mm_s": 3.9, "pressure_bar": 5.7}

# (temperature, vibration, pressure, anomaly, score) from reference_examples.json
EXAMPLES = [
    (44.0, 2.4, 6.1, False, 0.0278), (47.5, 2.9, 5.9, False, 0.1041),
    (58.0, 5.5, 4.8, True, 0.9868), (51.2, 3.9, 5.7, True, 0.5368),
    (62.3, 4.8, 5.0, True, 0.9689), (39.0, 1.8, 6.6, False, 0.0041),
    (53.0, 4.6, 5.3, True, 0.8631), (46.0, 6.2, 5.5, True, 0.9764),
]

# Run test functions multiple times with different inputs 
@pytest.mark.parametrize("t,v,p,anomaly,score", EXAMPLES)
def test_reference(t, v, p, anomaly, score):
    body = {**VALID, "temperature_c": t, "vibration_mm_s": v, "pressure_bar": p}
    result = client.post("/predict", json=body).json()
    assert result["anomaly"] is anomaly
    assert result["score"] == pytest.approx(score, abs=1e-4)

# Validate that invalid sensor readings are rejected with HTTP 422.
@pytest.mark.parametrize("change", [
    {"temperature_c": "hot"}, {"temperature_c": "51"}, {"vibration_mm_s": -1},
    {"pressure_bar": None}, {"sensor_id": ""},
])
def test_bad_input(change):
    assert client.post("/predict", json={**VALID, **change}).status_code == 422

def test_health():
    assert client.get("/health").json() == {"status": "ok"}

def test_missing_field():
    assert client.post("/predict", json={"sensor_id": "P-1"}).status_code == 422

# Added tests for non-finite numeric values (NaN and Infinity).
# These must be rejected before reaching the prediction model.
@pytest.mark.parametrize("value", ["NaN", "Infinity", "1e999"])
def test_non_finite(value):
    body = '{"sensor_id":"P-1","temperature_c":%s,"vibration_mm_s":2,"pressure_bar":6}' % value
    response = client.post("/predict", content=body, headers={"content-type": "application/json"})
    assert response.status_code == 422