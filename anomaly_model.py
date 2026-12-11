# Pump anomaly model - handover from ML team
# Written by: Sam (ML Engineer)
# Trained on Q3 pump sensor data. Works on my machine!

import json
import math

# load params
PARAMS = json.load(open("/home/sam/projects/pump-model/model_params.json"))


def predict(reading):
    # reading is a dict from the sensor gateway, e.g.
    # {"sensor_id": "P-104", "temperature_c": 51.2, "vibration_mm_s": 3.9, "pressure_bar": 5.7}
    x = [reading["vibration_mm_s"], reading["temperature_c"], reading["pressure_bar"]]

    # standardise
    z = PARAMS["bias"]
    for i in range(len(x)):
        scaled = (x[i] - PARAMS["means"][i]) / PARAMS["stds"][i]
        z = z + PARAMS["weights"][i] * scaled

    score = 1 / (1 + math.exp(-z))
    print("score is", score)

    if score > PARAMS["threshold"]:
        return {"sensor_id": reading["sensor_id"], "anomaly": True, "score": score}
    else:
        return {"sensor_id": reading["sensor_id"], "anomaly": False, "score": score}


if __name__ == "__main__":
    print(predict({"sensor_id": "P-104", "temperature_c": 51.2, "vibration_mm_s": 3.9, "pressure_bar": 5.7}))
