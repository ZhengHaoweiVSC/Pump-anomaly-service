import json
import math
from pathlib import Path

# load params not just on Sam's computer
PARAMS = json.loads((Path(__file__).parent / "model_params.json").read_text())


def predict(reading: dict) -> dict:
    
    # Take the order from the params file
    x = [reading[name] for name in PARAMS["features"]]

    # standardise appears to be right
    z = PARAMS["bias"]
    for i in range(len(x)):
        scaled = (x[i] - PARAMS["means"][i]) / PARAMS["stds"][i]
        z = z + PARAMS["weights"][i] * scaled

    # score seems right
    score = 1 / (1 + math.exp(-z))
    print("score is", score) 

    if score > PARAMS["threshold"]:
        return {"sensor_id": reading["sensor_id"], "anomaly": True, "score": score}
    else:
        return {"sensor_id": reading["sensor_id"], "anomaly": False, "score": score}

# Removed main print